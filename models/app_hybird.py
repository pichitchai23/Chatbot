import os
import json
import uuid
from datetime import datetime
import chainlit as cl

# นำเข้า LlamaIndex และเครื่องมือที่จำเป็น
from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama
from llama_index.core.memory import ChatMemoryBuffer
from llama_index.core.chat_engine import ContextChatEngine
from llama_index.retrievers.bm25 import BM25Retriever
from llama_index.core.retrievers import QueryFusionRetriever

# --- ตั้งค่าตำแหน่งเก็บ Log ---
LOG_DIR = r"C:\งานอัดคลิป\log"
os.makedirs(LOG_DIR, exist_ok=True) # สร้างโฟลเดอร์อัตโนมัติถ้ายังไม่มี
LOG_FILE = os.path.join(LOG_DIR, "chat_log.jsonl")

@cl.on_chat_start
async def on_chat_start():
    # สร้าง Session ID แบบสุ่มเพื่อให้รู้ว่าเป็นการคุยรอบเดียวกัน
    session_id = str(uuid.uuid4())
    cl.user_session.set("session_id", session_id)

    # ส่งข้อความต้อนรับระหว่างรอโหลดข้อมูล
    msg = cl.Message(content="กำลังโหลดฐานข้อมูลและเตรียมความพร้อมของ AI กรุณารอสักครู่... ⏳")
    await msg.send()

    try:
        # 1. ตั้งค่าโมเดล LLM และ Embedding (รันผ่าน Ollama ในเครื่อง)
        Settings.llm = Ollama(model="gemma3:4b", request_timeout=120.0, temperature=0.3)
        Settings.embed_model = OllamaEmbedding(model_name="bge-m3:567m")

        # 2. โหลดฐานข้อมูล LlamaIndex จากโฟลเดอร์
        db_dir = r"C:\งานอัดคลิป\Database"
        storage_context = StorageContext.from_defaults(persist_dir=db_dir)
        index = load_index_from_storage(storage_context)

        # 3. เตรียมระบบ Hybrid Search (Vector + Keyword)
        # 3.1 ตัวค้นหาแบบ Vector (ค้นหาด้วยความหมาย)
        vector_retriever = index.as_retriever(similarity_top_k=2)
        
        # 3.2 ตัวค้นหาแบบ BM25 (ค้นหาด้วยคีย์เวิร์ดเป๊ะๆ)
        nodes = list(index.docstore.docs.values())
        bm25_retriever = BM25Retriever.from_defaults(nodes=nodes, similarity_top_k=2)

        # 3.3 นำ 2 ระบบมารวมร่างกัน
        hybrid_retriever = QueryFusionRetriever(
            [vector_retriever, bm25_retriever],
            similarity_top_k=3, # ดึงข้อมูลที่ดีที่สุด 3 ชิ้น
            num_queries=1,
            mode="reciprocal_rank_fusion",
        )

        # 4. สร้าง Memory ให้บอทจำประวัติแชทได้ (จำได้สูงสุด 3,000 token)
        memory = ChatMemoryBuffer.from_defaults(token_limit=3000)

        # 5. สร้าง Chat Engine แบบ Hybrid + Memory
        chat_engine = ContextChatEngine.from_defaults(
            retriever=hybrid_retriever,
            memory=memory,
            system_prompt=(
                "คุณชื่อว่าน้องออมสิน เป็นผู้ช่วยอัจฉริยะที่เชี่ยวชาญด้านระเบียบการและขั้นตอนต่างๆ ของกรมที่ดิน "
                "จงตอบคำถามเป็นภาษาไทยอย่างสุภาพ แม่นยำ และอ้างอิงจากข้อมูลที่ได้รับมาเท่านั้น "
                "ถ้าในข้อมูลไม่มีคำตอบ ให้บอกตรงๆ ว่าไม่มีข้อมูล ไม่ต้องแต่งเรื่องขึ้นมาเอง"
            ),
            llm=Settings.llm
        )

        # เก็บ Chat Engine ไว้ใน Session เพื่อให้จดจำประวัติการคุยต่อเนื่องได้
        cl.user_session.set("chat_engine", chat_engine)

        # อัปเดตข้อความเมื่อโหลดเสร็จ
        msg.content = "✅ **น้องออมสิน** พร้อมให้บริการแล้วค่ะ! ลองพิมพ์คำถามเกี่ยวกับการอายัดที่ดิน หรือระเบียบการต่างๆ ได้เลยค่ะ"
        await msg.update()

    except Exception as e:
        msg.content = f"❌ เกิดข้อผิดพลาดในการโหลดระบบ: {str(e)}"
        await msg.update()


@cl.on_message
async def on_message(message: cl.Message):
    # ดึง Chat Engine และ Session ID ออกมาจาก Session
    chat_engine = cl.user_session.get("chat_engine")
    session_id = cl.user_session.get("session_id")

    if not chat_engine:
        await cl.Message(content="ระบบยังไม่พร้อมใช้งาน กรุณารีเฟรชหน้าเว็บใหม่อีกครั้งค่ะ").send()
        return

    # สร้างกล่องข้อความเปล่าๆ รอก่อน (สำหรับทำเอฟเฟกต์ค่อยๆ พิมพ์)
    msg = cl.Message(content="")
    await msg.send()

    # จับเวลาประมวลผล
    start_time = datetime.now()

    try:
        # ใช้ฟังก์ชันทำ Streaming ข้อความแบบ Asynchronous
        response = await cl.make_async(chat_engine.stream_chat)(message.content)

        # วนลูปนำตัวอักษรที่ AI ทยอยคิดออก มาใส่ในกล่องข้อความบนหน้าเว็บ และเก็บเป็นข้อความเต็ม
        full_answer = ""
        for token in response.response_gen:
            await msg.stream_token(token)
            full_answer += token

        # อัปเดตข้อความครั้งสุดท้ายเมื่อ AI พิมพ์จบ
        await msg.update()

        # --- ส่วนของการบันทึก Log ---
        
        # 1. ดึงข้อมูลอ้างอิง (Source Nodes) ที่ RAG ค้นหามาได้
        sources = []
        if hasattr(response, 'source_nodes'):
            for node in response.source_nodes:
                sources.append({
                    "score": float(node.score) if node.score else None,
                    "text": node.get_text(),
                    "file_name": node.metadata.get('file_name', 'Unknown') # หาชื่อไฟล์ต้นฉบับ
                })

        # 2. สร้างโครงสร้างข้อมูลสำหรับเขียนลง Log
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "session_id": session_id,
            "question": message.content,
            "answer": full_answer,
            "sources": sources,
            "processing_time_sec": round((datetime.now() - start_time).total_seconds(), 2)
        }

        # 3. บันทึกเพิ่มต่อท้ายไฟล์ (Append) ในรูปแบบ JSON Lines
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
            
    except Exception as e:
        await cl.Message(content=f"⚠️ เกิดข้อผิดพลาดในการตอบคำถาม: {str(e)}").send()