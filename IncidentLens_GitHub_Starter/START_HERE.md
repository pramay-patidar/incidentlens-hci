# IncidentLens — Start here

A beginner-friendly project scaffold for Pramay Patidar, aligned with the proposed
MBZUAI MSc HCI research direction. It is a starting point, not completed AI
research; no participant data or evaluation results exist.

## 1. Create your GitHub account
- Go to https://github.com/signup and complete the account registration and email
  verification yourself. Do not share passwords, verification codes or access tokens.
- Suggested username: pramay-patidar (availability not verified).
- Set your display name to Pramay Patidar.
- Suggested bio: Banking technology engineer | Python automation | Exploring human-centered AI and HCI.
- Create a **public** repository whose name is exactly your chosen username. Add
  its README using the contents of PROFILE_README.md. The profile README appears
  publicly; omit details you do not wish to share.
- Create a separate **private** repository named incidentlens-hci. Do not make it
  public until you have verified the code, documentation and privacy.

Official GitHub profile setup instructions:
https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
Repository creation instructions:
https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository

## 2. Upload the starter
Download and unzip this package. Open the private incidentlens-hci repository in
GitHub, use Add file > Upload files (or the upload link on an empty repository),
and upload the CONTENTS of the incidentlens-hci directory, not the outer folder.
Make sure README.md, data and tests appear directly in the repository root.
If uploading via the website omits hidden .gitignore, add it separately.

For GitHub Desktop, if available, clone the private repository first, copy these
files into the cloned folder, inspect changes and commit. Use meaningful commits
only for actual work you understand and performed.

## 3. Run the initial offline demo
Open a terminal in the incidentlens-hci folder. Python 3.10+ is sufficient; this
initial scripted demo needs no external packages, no API key and no model download.

    python app.py
    python -m unittest discover -s tests -v

On macOS/Linux, use python3 if python is unavailable. On Windows, py -3 also works.

Choose a synthetic incident and the interface condition. Submit a diagnosis; the
demo displays the answer afterwards. B/C currently use fixed simulated suggestions,
NOT an LLM. Inspect the JSON and Python before changing the code.

## 4. How to proceed
Read docs/PROJECT_PLAN.md and docs/EVALUATION_PROTOCOL.md. Work through milestones
one at a time. Do not recruit any participants before obtaining appropriate consent
and any required approval. Do not use real client logs, names, transaction details,
API secrets, production access, or employer-internal artifacts.
