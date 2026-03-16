from llama_index.core import StorageContext, load_index_from_storage, Settings
from llama_index.embeddings.ollama import OllamaEmbedding
from llama_index.llms.ollama import Ollama

def run_rag_chatbot():
    # 1. ตั้งค่าโมเดลให้ตรงกับที่มีในเครื่อง
    print("กำลังเตรียมความพร้อมของสมอง (LLM) และระบบค้นหา...")
    Settings.llm = Ollama(model="gemma3:4b", request_timeout=120.0)
    Settings.embed_model = OllamaEmbedding(model_name="bge-m3:567m")

    # 2. โหลดฐานข้อมูลจากโฟลเดอร์ Database
    db_dir = r"C:\งานอัดคลิป\Database"
    try:
        storage_context = StorageContext.from_defaults(persist_dir=db_dir)
        index = load_index_from_storage(storage_context)
    except Exception as e:
        print(f"หาฐานข้อมูลไม่พบ กรุณาเช็ค path ให้ถูกต้อง: {e}")
        return

    # 3. สร้าง Chat Engine (หัวใจหลักของแชทบอท RAG)
    # chat_mode="context" หมายความว่า ทุกครั้งที่เราพิมพ์ถาม มันจะไปค้นหาข้อมูลที่เกี่ยวข้องจาก DB
    # แล้วนำข้อมูลนั้นไปแปะรวมกับ "ประวัติการแชท" ก่อนส่งให้โมเดลตอบ
    chat_engine = index.as_chat_engine(
        chat_mode="context",
        system_prompt=(
            "คุณคือผู้ช่วยอัจฉริยะที่เชี่ยวชาญด้านระเบียบการและขั้นตอนของกรมที่ดิน "
            "จงตอบคำถามเป็นภาษาไทยอย่างสุภาพ แม่นยำ และอ้างอิงจากข้อมูล (Context) ที่ได้รับมาเท่านั้น "
            "ถ้าในข้อมูลไม่มีคำตอบ ให้บอกตรงๆ ว่าไม่มีข้อมูล ไม่ต้องแต่งเรื่องขึ้นมาเอง"
        )
    )

    print("\n" + "="*50)
    print("🤖 RAG Chatbot พร้อมใช้งานแล้ว! (พิมพ์ 'exit' หรือ 'quit' เพื่อเลิกใช้งาน)")
    print("="*50 + "\n")

    # 4. สร้างลูปสำหรับคุยต่อเนื่องแบบ Terminal แชท
    while True:
        user_input = input("คุณ: ")
        
        # ดักจับคำสั่งออกจากโปรแกรม
        if user_input.lower() in ['exit', 'quit']:
            print("จบการสนทนา...")
            break
            
        if not user_input.strip():
            continue

        try:
            print("Gemma3: ", end="", flush=True)
            
            # ใช้ stream_chat เพื่อให้ตัวอักษรค่อยๆ ไหลออกมาเหมือน AI ของจริง
            streaming_response = chat_engine.stream_chat(user_input)
            
            for token in streaming_response.response_gen:
                print(token, end="", flush=True)
                
            print("\n" + "-"*40)
            
        except Exception as e:
            print(f"\n[เกิดข้อผิดพลาด: {e}]")

if __name__ == "__main__":
    run_rag_chatbot()