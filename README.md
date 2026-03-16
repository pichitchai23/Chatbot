# 🏛️ RAG Chatbot ระเบียบการกรมที่ดิน (น้องออมสิน)

แอปพลิเคชันแชทบอทอัจฉริยะ (RAG - Retrieval-Augmented Generation) สำหรับให้บริการข้อมูล ถาม-ตอบ เกี่ยวกับระเบียบการและขั้นตอนต่างๆ ของกรมที่ดิน พัฒนาด้วย Python และใช้งานโมเดลภาษาขนาดใหญ่ (LLM) แบบ Local ผ่าน Ollama เพื่อความปลอดภัยของข้อมูล

## ✨ ฟีเจอร์หลัก (Features)
* **🤖 แชทบอทอัจฉริยะ:** โต้ตอบและให้คำปรึกษาได้อย่างเป็นธรรมชาติ พร้อมระบบจดจำบริบทการสนทนา (Chat Memory)
* **🔍 ระบบค้นหาแบบ Hybrid Search:** ผสมผสานการค้นหาด้วยความหมาย (Vector Search) และการค้นหาด้วยคีย์เวิร์ด (BM25) เพื่อความแม่นยำสูงสุด แม้เป็นการค้นหาเลขคำสั่งหรือมาตรากฎหมาย
* **💬 User Interface สวยงาม:** หน้าต่างแชทใช้งานง่าย สไตล์ ChatGPT พัฒนาด้วย [Chainlit](https://docs.chainlit.io/) พร้อมเอฟเฟกต์ Streaming Text
* **📝 ระบบจัดเก็บประวัติ (Logging):** บันทึกการสนทนาและข้อมูลการประมวลผลทั้งหมดในรูปแบบ `.jsonl` เพื่อนำไปวิเคราะห์และพัฒนาโมเดลต่อในอนาคต

## 🛠️ เทคโนโลยีที่ใช้ (Tech Stack)
* **Language:** Python
* **Framework:** LlamaIndex, Chainlit
* **LLM Engine:** Ollama
* **Language Model:** `gemma3:4b`
* **Embedding Model:** `bge-m3:567m`

## ⚙️ สิ่งที่ต้องมีก่อนการติดตั้ง (Prerequisites)
1. ติดตั้ง [Python](https://www.python.org/downloads/) (เวอร์ชัน 3.8 ขึ้นไป)
2. ติดตั้ง [Ollama](https://ollama.com/) สำหรับรันโมเดลแบบ Local
3. ดาวน์โหลดโมเดลที่ต้องใช้ผ่าน Terminal/CMD:
   ```bash
   ollama pull gemma3:4b
   ollama pull bge-m3:567m


   
