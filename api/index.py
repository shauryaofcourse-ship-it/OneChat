from flask import Flask, jsonify
from flask_cors import CORS
import random

app = Flask(__name__)
CORS(app)

#stores active sessions
sessions = {}

@app.route("/api/generate")
def generate_code():
	#Random code generating
	code= str(random.randint(1000,9999))
	
	#store sessions [chats]
	sessions[code]={
	"messages": []
	}
	
	print(sessions)
	
	return "Generated Code:" + code
	
@app.route("/")
def home():
	return "Backend Running"
	
#username search

@app.route("/api/search/<code>")
def search_code(code):
	if code in sessions:
		return "Found"
	else:
		
		return "No Active Address Found.Please try again or generate a new code."
		
#send messages

@app.route("/api/send/<code>/<message>")
def send_message(code, message):
	
	if code in sessions:
		
		sessions[code]["messages"].append(message)
		
		return "Message OK"
	return "Not OK"
	
	
#message recieving
@app.route("/api/messages/<code>")
def get_messages(code):
	
	if code in sessions:
		return jsonify(sessions[code]["messages"])
	
	return jsonify([])


#Browser Line at bottom always !!
