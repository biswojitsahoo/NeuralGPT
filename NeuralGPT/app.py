from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)
app.secret_key = "replace_this_with_a_random_secret"  # change for production

genai.configure(api_key="AIzaSyDtfENO9mazFn-bEkhK4puDnEZthJLj6xI")

 
# @app.route('/', methods=['GET', 'POST'])
# def ahome():
#     output_text = ""
#     if request.method == 'POST':
#         input_text = request.form.get('input_text')
#         response = genai.GenerativeModel("gemini-2.5-flash").generate_content(":1",(input_text))
#         output_text= response.text
#     return render_template('index.html', output_text = output_text)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    user_input = request.form['prompt']

    try:
        model = genai.GenerativeModel("gemini-2.5-flash")
        response = model.generate_content(user_input)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"error": str(e)})
 
if __name__ == '__main__':

    app.run(debug=True)
