import ollama

def continuous_chat():
    model_name = 'gemma3:4b'
    # เก็บประวัติการสนทนาไว้ใน list นี้ เพื่อให้ LLM จำบริบทได้
    messages = [
        {
            'role': 'system',
            'content': 'คุณคือผู้ช่วยอัจฉริยะที่ตอบคำถามเป็นภาษาไทยอย่างสุภาพและแม่นยำ'
        }
    ]

    print(f"--- เริ่มการสนทนากับ {model_name} (พิมพ์ 'exit' หรือ 'quit' เพื่อเลิกใช้งาน) ---")

    while True:
        # รับข้อความจาก User
        user_input = input("คุณ: ")
        
        # ตรวจสอบว่าต้องการเลิกใช้งานหรือไม่
        if user_input.lower() in ['exit', 'quit']:
            print("จบการทำงาน...")
            break

        # เพิ่มข้อความของ User เข้าไปในประวัติ
        messages.append({'role': 'user', 'content': user_input})

        try:
            # ส่งประวัติการสนทนาทั้งหมดไปให้โมเดล
            # ใช้ stream=True เพื่อให้โมเดลค่อยๆ พิมพ์คำตอบออกมาทีละคำ (ดู Advance ขึ้น)
            print("Gemma3: ", end='', flush=True)
            
            full_response = ""
            for chunk in ollama.chat(model=model_name, messages=messages, stream=True):
                content = chunk['message']['content']
                print(content, end='', flush=True)
                full_response += content
            
            print() # ขึ้นบรรทัดใหม่เมื่อตอบเสร็จ

            # เพิ่มคำตอบของ AI เข้าไปในประวัติเพื่อให้คุยต่อได้โดยไม่ลืมเรื่องเก่า
            messages.append({'role': 'assistant', 'content': full_response})

        except Exception as e:
            print(f"\nเกิดข้อผิดพลาด: {e}")
            break

if __name__ == "__main__":
    continuous_chat()