# GitFlow Workshop App

## Description

A simple pet application (`calculator.py`) created for hands-on learning during the **GitFlow Development Workshop**. This repository demonstrates collaborative development workflows using Git, with support for both GitFlow branching strategy and traditional plain-git workflows.

## Quick Start

### Clone the Repository

```bash
git clone https://bioinfo-git.cnic.es/jrmacias/gitflow-workshop-app.git
cd gitflow-workshop-app
```

### Set Up Your Environment in VS Code

#### 1. **Open the Project**

- Open VS Code and select `File → Open Folder`
- Navigate to the cloned `gitflow-workshop-app` directory
- Click "Open"

#### 2. **Install Python (if needed)**

- Ensure you have Python 3.8+ installed on your system
- To check: open a terminal and run `python --version`

#### 3. **Create a Virtual Environment**

- Press `Ctrl+`` (backtick) to open the VS Code terminal
- Run the following command:

     ```bash
     python3 -m venv .venv
     ```

- Activate the virtual environment:
  - **Linux/macOS**: `source .venv/bin/activate`
  - **Windows**: `.\.venv\Scripts\activate`

#### 4. **Select the Interpreter in VS Code**

- Press `Ctrl+Shift+P` to open the command palette
- Search for and select `Python: Select Interpreter`
- Choose the interpreter from the `venv` folder (usually shows as `./.venv/bin/python`)

#### 5. **Install Dependencies (if any)**

- In the terminal, run:

     ```bash
     pip install -r requirements.txt
     ```

- Or install dependencies as needed for the specific workshop module

#### 6. **Run the Application**

- Run the app directly in the terminal:

     ```bash
     python src/calculator.py
     ```

- Or use VS Code's run button (top-right play icon) if a launch configuration is set up

## Support

For workshop-related questions or issues:

- Refer to the workshop presentation here:
  - [GitFlow Development Workshop Slides](docs/Git-Workflow_Handson-workshop.pdf)
- Check the project issues tracker for common questions
