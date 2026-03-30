from fastapi import FastAPI
import boto3

app = FastAPI()

# AWS SES Configuration
ses_client = boto3.client(
    "ses",
    region_name="us-east-1",
    aws_access_key_id="YOUR_ACCESS_KEY"
    aws_secret_access_key="YOUR_SECRET_KEY"
)

@app.get("/")
def home():
    return {"message": "SES Email Service Running"}

@app.post("/send-email")
def send_email(to_email: str, username: str):

    subject = "Welcome to Our Application"

    html_body = f"""
    <html>
        <body>
            <h2 style="color:blue;">Welcome!</h2>
            <p>Hello <b>{username}</b>,</p>
            <p>Your registration was <b>successful</b>.</p>
            <p>We are happy to have you.</p>
            <br>
            <p>Regards,<br>Team</p>
        </body>
    </html>
    """

    try:
        response = ses_client.send_email(
            Source="gangulamani535@gmail.com",  # verified email addess
            Destination={
                "ToAddresses": [to_email]
            },
            Message={
                "Subject": {"Data": subject},
                "Body": {
                    "Html": {"Data": html_body}
                }
            }
        )

        return {
            "status": "Success",
            "message": "Email sent successfully",
            "response": response
        }

    except Exception as e:
        return {
            "status": "Error",
            "message": str(e)
        }