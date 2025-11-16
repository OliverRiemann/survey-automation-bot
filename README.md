# 🗳️ Survey Automation Bot for Elector Categorization

This project automates the end-to-end process of filling out an online voter categorization form and retrieving the resulting classification via email. It combines **Selenium**-based browser automation with **Gmail API integration** to create a repeatable, scalable pipeline — ideal for political consulting, survey operations, or any high-volume web form task.

> Input → Web Form → Email Inbox → Clean Output (DataFrame-ready)

---

## Demo

![Demo of the bot filling a form and retrieving classification](demo.gif)

---

## Features

- Automatically fills and submits an online form using Selenium
- Accesses a Gmail inbox to extract classification results
- Parses email content and stores it in structured format
- Scalable: supports looping over many entries
- Modular, with well-separated functions for preprocessing, automation, and extraction

---

## Technologies

- **Python**
- **Selenium**
- **Pandas**
- **Gmail API / IMAP**
- **Regex**
- **Jupyter Notebook**

---

## How It Works

1. **Prepare Input**  
   Provide a CSV or dictionary with user responses.

2. **Form Submission**  
   The bot launches a browser (headless optional), fills out the form, and submits it.

3. **Result Retrieval**  
   The bot accesses Gmail, searches for the corresponding result email, and extracts the classification.

4. **Final Output**  
   A DataFrame containing input + classification is generated and ready for analysis.

---