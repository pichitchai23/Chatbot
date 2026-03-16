import os
import glob
from markitdown import MarkItDown

def process_docx_files():
    # กำหนดโฟลเดอร์ต้นทางและปลายทาง
    input_dir = r"C:\งานอัดคลิป\data\การอายัดที่ดิน"
    output_dir = r"C:\งานอัดคลิป\data\txt"

    # สร้างโฟลเดอร์ปลายทางถ้ายังไม่มี
    os.makedirs(output_dir, exist_ok=True)

    # ค้นหาเฉพาะไฟล์ .docx ทั้งหมดในโฟลเดอร์
    docx_files = glob.glob(os.path.join(input_dir, "*.docx"))

    print(f"พบไฟล์ .docx ทั้งหมด {len(docx_files)} ไฟล์ กำลังเริ่มดำเนินการ...\n")

    # เรียกใช้งาน MarkItDown
    md = MarkItDown()

    for file_path in docx_files:
        try:
            print(f"กำลังสกัดข้อความ: {os.path.basename(file_path)}")
            
            # แปลงไฟล์ .docx เป็น Markdown (ตารางจะถูกรักษาโครงสร้างไว้)
            result = md.convert(file_path)
            markdown_content = result.text_content
            
            # สร้างชื่อไฟล์ปลายทางโดยเปลี่ยนนามสกุลเป็น .txt
            base_name = os.path.splitext(os.path.basename(file_path))[0]
            output_file = os.path.join(output_dir, f"{base_name}.txt")
            
            # บันทึกไฟล์เป็น UTF-8 เพื่อให้อ่านภาษาไทยได้สมบูรณ์
            with open(output_file, "w", encoding="utf-8") as f:
                f.write(markdown_content)
                
            print(f"สำเร็จ -> {output_file}\n")
                
        except Exception as e:
            print(f"เกิดข้อผิดพลาดกับไฟล์ {os.path.basename(file_path)}: {str(e)}\n")

    print("เสร็จสิ้นการแปลงไฟล์ทั้งหมด!")

if __name__ == "__main__":
    process_docx_files()