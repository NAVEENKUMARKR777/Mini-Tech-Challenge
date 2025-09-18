# Customer Call Analysis App

A Python Flask application that analyzes customer call transcripts using the Groq API to provide AI-powered summaries and sentiment analysis.

## Features

- **Web Interface**: Simple HTML form to input customer call transcripts
- **API Endpoint**: RESTful API for programmatic access
- **AI Analysis**: Uses Groq API with Llama 4 Maverick model for:
  - 2-3 sentence conversation summaries
  - Sentiment analysis (Positive/Neutral/Negative)
- **CSV Export**: Automatically saves results to `call_analysis.csv`
- **Console Output**: Prints results to console as required
- **Real-time Processing**: Instant analysis and results display

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Get Groq API Key

1. Visit [Groq Console](https://console.groq.com/)
2. Sign up or log in
3. Create a new API key
4. Copy the API key

### 3. Configure API Key

Create a `.env` file in the project directory:

```bash
GROQ_API_KEY=your_groq_api_key_here
```

Or set it as an environment variable:

```bash
# Windows
set GROQ_API_KEY=your_groq_api_key_here

# macOS/Linux
export GROQ_API_KEY=your_groq_api_key_here
```

### 4. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## Usage

### Web Interface

1. Open your browser and go to `http://localhost:5000`
2. Paste a customer call transcript in the text area
3. Click "Analyze Transcript"
4. View the summary, sentiment, and CSV file location

### API Usage

Send a POST request to `/api/analyze`:

```bash
curl -X POST http://localhost:5000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{"transcript": "Hi, I was trying to book a slot yesterday but the payment failed..."}'
```

## Example Output

**Input:**
```
Hi, I was trying to book a slot yesterday but the payment failed. I've been trying to get this appointment for weeks and now I'm worried I won't be able to get the time I need. This is really frustrating because I've already taken time off work for this. Can you please help me resolve this payment issue and get my appointment booked?
```

**Console Output:**
```
============================================================
CUSTOMER CALL ANALYSIS RESULTS
============================================================
Original Transcript: Hi, I was trying to book a slot yesterday but the payment failed...

Summary: The customer is experiencing frustration due to a failed payment while attempting to book an appointment, which they've been trying to secure for weeks. They've already taken time off work and are concerned they won't be able to get the desired appointment time. The customer is seeking assistance to resolve the payment issue and book their appointment.

Sentiment: Negative
============================================================
```

**CSV File:** `call_analysis.csv`

## File Structure

```
├── app.py              # Main Flask application (all functionality)
├── requirements.txt    # Python dependencies
└── call_analysis.csv  # Generated CSV file (created after first use)
```

## API Endpoints

- `GET /` - Web interface
- `POST /analyze` - Web form submission
- `POST /api/analyze` - API endpoint for programmatic access

## CSV Output Format

The application generates a CSV file with the following columns:
- **Transcript**: Original customer call transcript
- **Summary**: AI-generated 2-3 sentence summary
- **Sentiment**: Sentiment analysis result (Positive/Neutral/Negative)

## Technical Details

- **Framework**: Flask 2.3.3
- **AI Model**: Groq API with `meta-llama/llama-4-maverick-17b-128e-instruct`
- **Data Processing**: pandas 2.0.3
- **Environment**: python-dotenv 1.0.0

## Requirements

- Python 3.7+
- Groq API key
- Internet connection for AI processing

## Troubleshooting

1. **API Key Error**: Make sure your Groq API key is correctly set in the `.env` file
2. **Connection Error**: Ensure the Flask app is running on port 5000
3. **Import Error**: Install all dependencies with `pip install -r requirements.txt`
4. **Model Error**: The app uses the latest Llama 4 Maverick model via Groq API

## Task Completion

This application fulfills all requirements from the Mini Tech Challenge:

✅ **Python server/app** - Flask application  
✅ **Accept transcript input** - Web UI and API endpoints  
✅ **Groq API integration** - Summarization and sentiment analysis  
✅ **2-3 sentence summaries** - AI-generated summaries  
✅ **Sentiment analysis** - Positive/Neutral/Negative classification  
✅ **Console output** - Prints original transcript, summary, and sentiment  
✅ **CSV export** - Saves to `call_analysis.csv` with 3 columns  
✅ **Example flow** - Works with the provided sample transcript  

## License

This project is created for the Mini Tech Challenge.
