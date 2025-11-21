from flask import Flask, render_template, request

app = Flask(__name__)

# Home Page Route
@app.route('/')
def home():
    personal_info = {
        "name": "Rudrapratap Singh Rathore",
        "role": "Python Developer Intern",
        "about": "Hello! I am a passionate Python Developer Intern with a keen interest in building scalable web applications. Currently, I am exploring Flask, SQL, and AI to enhance my backend development skills. I love solving complex problems using code.",
        "skills": ["Python", "Git", "Flask", "SQL", "Java", "HTML", "CSS", "JavaScript"],
        
        # Certificates Data (Jinja2 loop will use this)
        "certificates": [
            {"title": "Oracle Cloud Infrastructure 2025 certified  Developer Professional", "issuer": "oracle", "link": "https://catalog-education.oracle.com/ords/certview/sharebadge?id=6A2A14F7AA446853D2A5B9BB37A2C48121DCCED2E647DFC3F7112B43EEC444BF"},
            {"title": "Oracle Cloud Infrastructure 2025 Certified DevOps Professional", "issuer": "Oracle", "link": "https://catalog-education.oracle.com/pls/certview/sharebadge?id=4F4CBCCFEA200156BA71A8962CB6F2B4F076CA2A2B4B4C0C8B6E90BF0FC4BBD4"},
            
        ]
    }
    return render_template('index.html', info=personal_info)

# Contact Form Route
@app.route('/contact', methods=['POST'])
def contact():
    name = request.form.get('name')
    message = request.form.get('message')
    return f"Thank you {name}! Your message received: {message}"

# Main execution block (FIXED)
if __name__ == "__main__":
    app.run(debug=True)