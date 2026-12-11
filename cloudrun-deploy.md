# Publish JalRakshak AI Pro on Google Cloud Run

This project is a Flask app and includes a Dockerfile.

## Before publishing
- Ask a parent/teacher to supervise the cloud account and billing settings.
- Review Google Cloud pricing and set budget alerts.
- Keep API keys private. Never put secrets in source code or GitHub.
- Add `GEMINI_API_KEY` and `CREATORS` as Cloud Run environment variables or Secret Manager secrets.

## Deploy using Google Cloud Console
1. Create/select a Google Cloud project.
2. Enable Cloud Run and Cloud Build APIs.
3. Open Cloud Run and choose Create service / deploy from source or repository.
4. Upload/connect this project folder as supported by the console workflow, or use Google Cloud CLI with the included Dockerfile.
5. Set container port to 8080 if asked.
6. Set environment variables: `CREATORS` and (optionally) `GEMINI_MODEL`.
7. Store `GEMINI_API_KEY` as a secret; map it to the Cloud Run service.
8. Deploy and test the generated HTTPS URL.
9. Restrict access or add authentication if you later store farmer data.

Cloud providers change console labels and pricing. Follow the current Cloud Run documentation:
https://cloud.google.com/run/docs/deploying
