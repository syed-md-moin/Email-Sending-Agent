
# Email Sending Agent

An AI-powered email assistant built with Python, Streamlit, LangChain, LangGraph, and Groq.

Email Sending Agent helps users compose and send emails through a conversational interface. Users can describe the purpose of an email and provide a recipient's address. The agent uses a language model to generate the email content and an SMTP tool to send it.

## Features

- **Conversational email creation:** Describe the email you want to send in natural language.
- **AI-generated content:** Generate an email subject and body from the user's instructions.
- **Gmail SMTP integration:** Send emails through Gmail's SMTP server.
- **Recipient handling:** Collect the recipient's email address before composing the message.
- **Conversation memory:** Maintain conversation state during the active session.
- **Streamlit interface:** Interact with the agent through a simple web application.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Chat interface |
| LangChain | Agent creation and tool integration |
| LangGraph | Agent execution and in-memory checkpointing |
| Groq | Language model inference |
| Qwen3.8-27B | Configured language model |
| SMTP | Email delivery |
| Gmail | Email service provider |
| python-dotenv | Environment variable management |

## How It Works

```text
        User Request
             |
             v
      Streamlit Chat UI
             |
             v
        AI Email Agent
             |
             v
    Collect Recipient and
       Email Purpose
             |
             v
      Generate Email
      Subject and Body
             |
             v
     Review and Confirm
             |
             v
       Gmail SMTP Tool
             |
             v
       Email Delivery
```

### 1. User Input

The user describes the purpose of the email and provides the recipient's email address through the chat interface.

### 2. Email Generation

The language model generates a suitable subject and a short email body based on the user's instructions.

### 3. Email Review

The generated email should be presented to the user for review before sending.

### 4. Email Delivery

The email tool connects to Gmail's SMTP server and sends the message to the specified recipient.

**Note:** The current agent prompt contains conflicting instructions about approval. Explicit confirmation before sending should be enforced in the application before using it with real email accounts.

## Project Structure

```text
Email-Sending-Agent/
│
├── agent.py
├── app.py
├── tools.py
├── requirements.txt
├── .gitignore
└── README.md
```

| File | Description |
|---|---|
| `app.py` | Streamlit interface and chat handling |
| `agent.py` | Agent configuration, model initialization, and system prompt |
| `tools.py` | Gmail SMTP integration and email-sending tool |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Files excluded from version control |
| `README.md` | Project documentation |

## Getting Started

### Prerequisites

- Python 3.10 or later
- pip
- A Groq API key
- A Gmail account
- Gmail SMTP access with an app password

### 1. Clone the Repository

```bash
git clone https://github.com/syed-md-moin/Email-Sending-Agent.git
```

### 2. Navigate to the Project Directory

```bash
cd Email-Sending-Agent
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment.

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API Credentials

Create a `.env` file in the project root directory.

```env
GROQ_API_KEY=your_groq_api_key
GMAIL_ADDRESS=your_gmail_address
GMAIL_APP_PASSWORD=your_gmail_app_password
```

Replace the placeholders with your own credentials.

The current `tools.py` implementation uses hardcoded SMTP credential variables. Before running the application with a real account, update the code to load `GMAIL_ADDRESS` and `GMAIL_APP_PASSWORD` from the environment.

The application also requires a Groq API key for language model inference.

**Never commit your `.env` file or expose your API keys and email app password in source code.**

### 6. Run the Application

```bash
streamlit run app.py
```

Streamlit will start the application and provide a local URL, usually:

```text
http://localhost:8501
```

Open the URL in your browser to interact with the email agent.

## Usage

1. Start the application.
2. Open the Streamlit interface.
3. Describe the email you want to send.
4. Provide the recipient's email address.
5. Review the generated subject and body.
6. Confirm the final email before sending.
7. Check your Gmail account for the sent message.

### Example Request

```text
Send an email to example@example.com
about requesting a meeting next week.
```

The agent can use this request to generate an appropriate subject and email body.

The example address is for demonstration only. Replace it with a recipient you are authorized to contact.

## Configuration

### Language Model

The agent uses the following model configuration:

```python
model=init_chat_model("groq:qwen/qwen3.8-27b")
```

The model can be changed to another model supported by your Groq account and the installed LangChain integration.

### Gmail SMTP

The current implementation uses Gmail's SMTP server:

```python
smtp_server = "smtp.gmail.com"
smtp_port = 587
```

The application uses STARTTLS to establish an encrypted connection before authenticating with Gmail.

Use a Gmail app password where supported. Do not use your regular Gmail account password.

## Current Limitations

- The application currently supports sending emails through Gmail SMTP.
- Email content is generated by an AI model and should be reviewed before sending.
- Conversation memory is maintained in memory and is not stored in a permanent database.
- The current implementation does not provide a dedicated email inbox or sent-mail history.
- Email delivery depends on Gmail SMTP availability and valid credentials.
- The current approval workflow needs to be corrected before sending real emails.

## Security Considerations

Email sending is an external action that cannot always be reversed.

Before using the agent with real email accounts:

- Store credentials in environment variables.
- Keep `.env` files out of version control.
- Require explicit user confirmation before sending.
- Validate recipient addresses.
- Handle SMTP errors without exposing credentials.
- Do not log passwords, app passwords, or sensitive email content.
- Use a unique conversation identifier for each user session.
- Review the repository's commit history for accidentally committed secrets.

## Future Improvements

Potential enhancements for future versions include:

- Add a dedicated email review and approval interface.
- Support email editing before sending.
- Add multiple email provider integrations.
- Maintain a history of sent emails.
- Improve SMTP error handling and delivery status reporting.
- Add email templates for common use cases.
- Introduce automated tests for the agent and email tool.

## Contributing

Contributions, suggestions, and improvements are welcome.

1. Fork the repository.
2. Create a new branch for your changes.
3. Commit your changes with clear messages.
4. Open a pull request describing your improvements.

## License

No license is currently specified in the repository.

If you plan to distribute or allow others to reuse this project, consider adding a license file.

## Author

**Syed Mohammed Moinuddin**

GitHub: [@syed-md-moin](https://github.com/syed-md-moin)

Project Repository: [Email-Sending-Agent](https://github.com/syed-md-moin/Email-Sending-Agent)
