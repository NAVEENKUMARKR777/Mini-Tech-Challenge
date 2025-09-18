from flask import Flask, request, jsonify, render_template_string
from groq import Groq
import pandas as pd
import os
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Groq API configuration
GROQ_API_KEY = os.getenv('GROQ_API_KEY')

if not GROQ_API_KEY:
    print("Warning: GROQ_API_KEY not found in environment variables.")
    print("Please set your Groq API key in a .env file or as an environment variable.")

app = Flask(__name__)

# Initialize Groq client
client = Groq(api_key=GROQ_API_KEY)

# HTML template for the simple UI
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Customer Call Analysis</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        .container { background: #f5f5f5; padding: 20px; border-radius: 8px; }
        textarea { width: 100%; height: 150px; margin: 10px 0; padding: 10px; border: 1px solid #ddd; border-radius: 4px; }
        button { background: #007bff; color: white; padding: 10px 20px; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #0056b3; }
        .result { margin-top: 20px; padding: 15px; background: white; border-radius: 4px; border-left: 4px solid #007bff; }
        .error { border-left-color: #dc3545; background: #f8d7da; }
        .success { border-left-color: #28a745; background: #d4edda; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Customer Call Analysis</h1>
        <p>Enter a customer call transcript below to get a summary and sentiment analysis:</p>
        
        <form id="transcriptForm">
            <textarea id="transcript" name="transcript" placeholder="Enter customer call transcript here..." required></textarea>
            <br>
            <button type="submit">Analyze Transcript</button>
        </form>
        
        <div id="result"></div>
    </div>

    <script>
        document.getElementById('transcriptForm').addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const transcript = document.getElementById('transcript').value;
            const resultDiv = document.getElementById('result');
            
            resultDiv.innerHTML = '<p>Analyzing transcript...</p>';
            
            try {
                const response = await fetch('/analyze', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json',
                    },
                    body: JSON.stringify({transcript: transcript})
                });
                
                const data = await response.json();
                
                if (data.success) {
                    resultDiv.innerHTML = `
                        <div class="result success">
                            <h3>Analysis Results:</h3>
                            <p><strong>Summary:</strong> ${data.summary}</p>
                            <p><strong>Sentiment:</strong> ${data.sentiment}</p>
                            <p><strong>CSV saved to:</strong> ${data.csv_file}</p>
                        </div>
                    `;
                } else {
                    resultDiv.innerHTML = `
                        <div class="result error">
                            <h3>Error:</h3>
                            <p>${data.error}</p>
                        </div>
                    `;
                }
            } catch (error) {
                resultDiv.innerHTML = `
                    <div class="result error">
                        <h3>Error:</h3>
                        <p>Failed to analyze transcript: ${error.message}</p>
                    </div>
                `;
            }
        });
    </script>
</body>
</html>
"""

@app.route('/')
def index():
    """Serve the main UI"""
    return render_template_string(HTML_TEMPLATE)

@app.route('/analyze', methods=['POST'])
def analyze_transcript():
    """Analyze transcript using Groq API"""
    try:
        data = request.get_json()
        transcript = data.get('transcript', '').strip()
        
        if not transcript:
            return jsonify({'success': False, 'error': 'No transcript provided'})
        
        # Generate summary using Groq
        summary = generate_summary(transcript)
        
        # Analyze sentiment using Groq
        sentiment = analyze_sentiment(transcript)
        
        # Print results to console as required
        print("\n" + "="*60)
        print("CUSTOMER CALL ANALYSIS RESULTS")
        print("="*60)
        print(f"Original Transcript: {transcript}")
        print()  # Empty line for spacing
        print(f"Summary: {summary}")
        print(f"Sentiment: {sentiment}")
        print("="*60)
        
        # Save to CSV
        csv_file = save_to_csv(transcript, summary, sentiment)
        
        return jsonify({
            'success': True,
            'summary': summary,
            'sentiment': sentiment,
            'csv_file': csv_file
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

def generate_summary(transcript):
    """Generate a 2-3 sentence summary using Groq API"""
    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-4-maverick-17b-128e-instruct",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful assistant that summarizes customer call transcripts in 2-3 concise sentences. Focus on the main issue or topic discussed."
                },
                {
                    "role": "user",
                    "content": f"Please summarize this customer call transcript in 2-3 sentences:\n\n{transcript}"
                }
            ],
            temperature=0.3,
            max_tokens=150
        )
        
        return response.choices[0].message.content.strip()
        
    except Exception as e:
        raise Exception(f"Failed to generate summary: {str(e)}")

def analyze_sentiment(transcript):
    """Analyze sentiment using Groq API"""
    try:
        response = client.chat.completions.create(
            model="meta-llama/llama-4-maverick-17b-128e-instruct",
            messages=[
                {
                    "role": "system",
                    "content": "You are a sentiment analysis expert. Analyze the customer's sentiment and respond with only one of these options: Positive, Neutral, or Negative."
                },
                {
                    "role": "user",
                    "content": f"Analyze the sentiment of this customer call transcript:\n\n{transcript}"
                }
            ],
            temperature=0.1,
            max_tokens=10
        )
        
        sentiment = response.choices[0].message.content.strip()
        
        # Normalize sentiment to ensure it's one of the expected values
        sentiment_lower = sentiment.lower()
        if 'positive' in sentiment_lower:
            return 'Positive'
        elif 'negative' in sentiment_lower:
            return 'Negative'
        else:
            return 'Neutral'
            
    except Exception as e:
        raise Exception(f"Failed to analyze sentiment: {str(e)}")

def save_to_csv(transcript, summary, sentiment):
    """Save the analysis results to a CSV file"""
    try:
        # Create data dictionary
        data = {
            'Transcript': [transcript],
            'Summary': [summary],
            'Sentiment': [sentiment]
        }
        
        # Create DataFrame
        df = pd.DataFrame(data)
        
        # Use the exact filename specified in the task
        filename = "call_analysis.csv"
        
        # Save to CSV
        df.to_csv(filename, index=False)
        
        return filename
        
    except Exception as e:
        raise Exception(f"Failed to save CSV: {str(e)}")

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for programmatic access"""
    try:
        data = request.get_json()
        transcript = data.get('transcript', '').strip()
        
        if not transcript:
            return jsonify({'success': False, 'error': 'No transcript provided'}), 400
        
        # Generate summary and sentiment
        summary = generate_summary(transcript)
        sentiment = analyze_sentiment(transcript)
        
        # Print results to console as required
        print("\n" + "="*60)
        print("CUSTOMER CALL ANALYSIS RESULTS")
        print("="*60)
        print(f"Original Transcript: {transcript}")
        print()  # Empty line for spacing
        print(f"Summary: {summary}")
        print(f"Sentiment: {sentiment}")
        print("="*60)
        
        # Save to CSV
        csv_file = save_to_csv(transcript, summary, sentiment)
        
        return jsonify({
            'success': True,
            'transcript': transcript,
            'summary': summary,
            'sentiment': sentiment,
            'csv_file': csv_file
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

if __name__ == '__main__':
    if not GROQ_API_KEY:
        print("Error: GROQ_API_KEY is required. Please set it in your environment variables or .env file.")
        exit(1)
    
    print("Starting Customer Call Analysis Server...")
    print("Open your browser and go to: http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)
