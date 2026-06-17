from flask import Flask, render_template, request

# Import toàn bộ các Class mật mã từ các bài thực hành trước của bạn
from playfair.playfair_cipher import PlayfairCipher

app = Flask(__name__)

# Khởi tạo các đối tượng xử lý thuật toán
playfair_cipher = PlayfairCipher()

@app.route('/')
def index():
    return render_template('index.html')



# --- 4. ROUTE PLAYFAIR CIPHER (Có tích hợp xuất ma trận) ---
@app.route('/playfair', methods=['GET', 'POST'])
def playfair_interface():
    result, input_text, key, action, matrix = "", "", "KEYWORD", "encrypt", []
    if request.method == 'POST':
        input_text = request.form.get('text', '')
        key = request.form.get('key', '')
        action = request.form.get('action', 'encrypt')
        
        # Sinh ma trận hiển thị kèm theo kết quả dựa trên key người dùng nhập
        matrix = playfair_cipher.create_matrix(key)
        
        if action == 'encrypt':
            result = playfair_cipher.playfair_encrypt(input_text, key)
        else:
            result = playfair_cipher.playfair_decrypt(input_text, key)
    return render_template('playfair.html', result=result, input_text=input_text, key=key, action=action, matrix=matrix)



if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5050, debug=True)