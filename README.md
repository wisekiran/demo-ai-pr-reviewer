# 👋 AI PR Reviewer — Live Demo
 
This repository demonstrates the **AI PR Reviewer Bot** in action. Click the link below to see the bot's automated code review on a real pull request.
 
---
 
## 👉 [See the Bot's Review](https://github.com/wisekiran/demo-ai-pr-reviewer/pull/1)
 
The bot automatically analyzed a pull request and posted a detailed review identifying bugs, security vulnerabilities, and performance issues — all within seconds of the PR being opened.
 
---
 
## 🤖 How It Works
 
1. A pull request is opened on GitHub
2. GitHub sends a webhook event to the deployed server
3. The app authenticates via GitHub App and fetches the PR diff
4. The diff is sent to **Google Gemini AI** for analysis
5. The AI-generated review is posted as a comment on the PR — automatically
 
---
 
## 🛠 Tech Stack
 
- **Python + Flask** — webhook server
- **Google Gemini API** — AI code review
- **GitHub Apps API** — native PR comments
- **Render** — cloud deployment, always on
 
---
 
## 📂 Source Code
 
**👉 [View the full project](https://github.com/wisekiran/ai-pr-reviewer)**
 
---
