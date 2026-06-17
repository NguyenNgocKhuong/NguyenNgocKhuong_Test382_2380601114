from flask import Flask, request, jsonify
from playfair.playfair_cipher import PlayfairCipher


app = Flask(__name__)

playfair_cipher = PlayfairCipher()




@app.route("/api/playfair/creatematrix", methods=["POST"])
def playfair_matrix():
    data = request.json
    key = data['key']
    return jsonify({'matrix': playfair_cipher.create_matrix(key)})

@app.route("/api/playfair/encrypt", methods=["POST"])
def playfair_encrypt():
    data = request.json
    plain_text = data['plain_text']
    key = data['key']
    return jsonify({'encrypted_message': playfair_cipher.playfair_encrypt(plain_text, key)})

@app.route("/api/playfair/decrypt", methods=["POST"])
def playfair_decrypt():
    data = request.json
    cipher_text = data['cipher_text']
    key = data['key']
    return jsonify({'decrypted_message': playfair_cipher.playfair_decrypt(cipher_text, key)})




if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)