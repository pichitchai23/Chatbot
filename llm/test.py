import ollama

# สั่งให้โมเดลตอบคำถาม
response = ollama.chat(model='gemma3:4b', messages=[
  {
    'role': 'user',
    'content': 'สวัสดี Gemma3 ช่วยแนะนำตัวหน่อย',
  },
])

# แสดงผลลัพธ์ที่ได้จากโมเดล
print(response['message']['content'])