from flask import Flask, request, render_template
from blockchain import Blockchain
app = Flask(__name__)
blockchain = Blockchain()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form.get('patient_name')
        age = request.form.get('age')
        medical_history = request.form.get('medical_history')

        if name and age and medical_history:
            data = {
                "patient_name": name,
                "age": age,
                "medical_history": medical_history
            }
            blockchain.add_block(data)
    chain_data = []
    for block in blockchain.chain:
        chain_data.append({
            "index": block.index,
            "timestamp": block.timestamp,
            "data": block.data,
            "previous_hash": block.previous_hash,
            "hash": block.hash
        })
    
    return render_template('index.html', chain_data=chain_data)

if __name__ == '__main__':
    app.run(debug=True)
