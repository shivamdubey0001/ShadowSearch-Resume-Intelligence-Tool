# 🔍 ShadowSearch - Resume Intelligence Tool

> **Created by Shivam Dubey** - Making resume analysis smarter, one skill at a time! 🚀

## 💡 What is ShadowSearch?

Hey there! 👋 Ever wondered what your resume *really* says about you? ShadowSearch is like having a super-smart friend who can read between the lines of any resume and tell you exactly what skills someone has (even the ones they forgot to mention!).

Think of it as a **resume detective** that helps recruiters and job seekers understand the true potential hidden in every CV.

## 🔥 The Problem We're Solving

**For Recruiters:**
- Spending hours reading resumes manually
- Missing hidden talents and skills
- Can't judge confidence levels from resume language
- Need to compare candidates quickly

**For Job Seekers:**
- Don't know what skills they're actually showing
- Missing keywords that matter to employers
- Unsure about their career positioning

## 🧠 How Does It Work? (Real Example)

Let's say someone writes this in their resume:
```
"Worked on Python scripts to automate tasks. Assisted in building a Django web app. 
Participated in college hackathons."
```

**ShadowSearch Magic Happens:**

```
🔍 SHADOWSEARCH ANALYSIS REPORT
================================

✅ INFERRED SKILLS:
   Python, Automation, Django, Problem Solving, Teamwork

❌ MISSING SKILLS (based on job requirements):
   REST API, Git, Docker, Testing

📈 CAREER STAGE: 
   Early Professional (0-2 years)

💬 CONFIDENCE LEVEL: 
   Medium (65/100)

🎯 WHY MEDIUM CONFIDENCE?
   - Used "Assisted" instead of "Led"
   - Shows participation rather than ownership
   - Suggests learning phase, not mastery

📊 RECOMMENDATIONS:
   - Add version control experience (Git)
   - Mention API development
   - Include deployment knowledge
```

Pretty cool, right? 😎

## 🗂️ Project Structure

```
shadowsearch/
│
├── main.py                 # The main command-line interface
├── resume_parser.py        # Extracts clean data from resumes
├── jd_analyzer.py         # Compares resume with job descriptions
├── skill_inferer.py       # Finds hidden skills intelligently
├── sentiment_checker.py   # Analyzes confidence and language tone
├── utils.py               # Helper functions for file handling
├── sample_data/
│   ├── sample_resume.txt  # Example resume for testing
│   └── sample_jd.txt      # Example job description
├── README.md              # This awesome guide!
└── requirements.txt       # All the libraries we need
```

## 🧩 What Each File Does

### 📄 **main.py** - The Command Center
This is where everything starts! It's like the brain that coordinates all other parts:
- Takes input from you (resume text, job description)
- Calls other modules to do their magic
- Shows you the final report in a beautiful format
- Saves everything to a file

### 🔍 **resume_parser.py** - The Text Cleaner
Think of this as a professional editor:
- Removes unnecessary words and formatting
- Extracts meaningful content
- Cleans up the text for analysis
- Uses smart text processing techniques

### 🎯 **jd_analyzer.py** - The Job Description Expert
This module is like a recruiter's assistant:
- Reads job descriptions and finds key requirements
- Compares what's needed vs what's in the resume
- Identifies missing skills and gaps
- Suggests improvements

### 🧠 **skill_inferer.py** - The Skill Detective
The smartest part of our tool:
- Looks for skills that aren't directly mentioned
- Uses context clues to understand expertise
- Identifies technical and soft skills
- Maps experience to skill levels

### 💭 **sentiment_checker.py** - The Confidence Analyzer
This is like having a psychology expert:
- Analyzes the language tone and confidence
- Detects leadership vs supportive roles
- Scores confidence from 0-100
- Gives personality insights

### 🛠️ **utils.py** - The Helper
All the behind-the-scenes support:
- File reading and writing
- Beautiful output formatting
- Report generation
- Common utility functions

## 🔧 Installation & Setup

**Step 1: Clone or Download**
```bash
git clone <your-repo-url>
cd shadowsearch
```

**Step 2: Install Required Libraries**
```bash
pip install -r requirements.txt
```

**Step 3: Download Language Models** (One-time setup)
```bash
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"
python -m spacy download en_core_web_sm
```

## 🚀 How to Use

**Basic Usage:**
```bash
python main.py
```

The tool will ask you:
1. **Resume text** (copy-paste or file path)
2. **Job description** (optional, but recommended)
3. **Output preferences** (display + save options)

**Example Session:**
```
🔍 Welcome to ShadowSearch!
==========================

📄 Enter resume text (or file path): sample_data/sample_resume.txt
🎯 Enter job description (optional): sample_data/sample_jd.txt
💾 Save report? (y/n): y

Analyzing... ⚡

[Beautiful report appears here]

✅ Report saved to: shadowsearch_report_2024.txt
```

## 📊 What You Get

### **Skill Analysis**
- **Found Skills**: What we detected in the resume
- **Inferred Skills**: Hidden abilities we discovered
- **Missing Skills**: What's needed but not mentioned
- **Skill Categories**: Technical, soft skills, tools, etc.

### **Career Intelligence**
- **Experience Level**: Fresher/Junior/Mid/Senior
- **Career Stage**: Student, Early Professional, Experienced, etc.
- **Industry Focus**: Web Development, Data Science, etc.

### **Confidence Metrics**
- **Language Confidence**: How assertively they present themselves
- **Leadership Indicators**: Signs of taking initiative
- **Growth Mindset**: Learning and development focus
- **Overall Score**: 0-100 confidence rating

### **Actionable Recommendations**
- Skills to add for better job matching
- Language improvements for stronger impact
- Missing keywords for ATS systems
- Career positioning advice

## 🎯 Use Cases

**For Recruiters:**
- Quickly assess candidate potential
- Find hidden gems in resume pile
- Compare candidates objectively
- Identify skill gaps for training

**For Job Seekers:**
- Optimize resume for specific jobs
- Discover your hidden strengths
- Improve confidence in presentation
- Align skills with market demands

**For Career Counselors:**
- Help students understand their profiles
- Guide career development paths
- Identify skill development needs
- Track progress over time

## 📈 Sample Output

```
🔍 SHADOWSEARCH INTELLIGENCE REPORT
===================================

👤 PROFILE ANALYSIS
Candidate shows early-stage technical competency with growing confidence.
Experience level suggests 0-2 years in software development.

✅ DETECTED SKILLS (8 found)
Technical: Python, Django, JavaScript, HTML/CSS
Soft Skills: Problem Solving, Teamwork, Communication, Time Management

🔮 INFERRED SKILLS (5 discovered)
- Web Development (from Django + JavaScript context)
- Database Management (implied by web app development)
- Agile Methodology (from hackathon participation)
- Version Control (standard in development roles)
- Testing & Debugging (essential development skill)

❌ SKILL GAPS (based on job requirements)
- REST API Development
- Cloud Platforms (AWS/Azure)
- CI/CD Pipeline
- Docker/Containerization
- Advanced Git Operations

📊 CONFIDENCE ANALYSIS
Overall Score: 68/100 (Growing Professional)

Language Patterns:
+ Uses action verbs effectively
+ Shows learning orientation
- Could demonstrate more leadership
- Needs stronger achievement language

🎯 RECOMMENDATIONS
1. Add specific project outcomes and metrics
2. Include version control and deployment experience
3. Mention API development and testing practices
4. Use more confident language ("Led" vs "Assisted")
5. Add cloud platform experience for modern roles
```

## 🔮 Future Enhancements

**Coming Soon:**
- 📁 **PDF Upload Support**: Direct PDF resume processing
- 🌐 **Web Interface**: Easy-to-use web application
- 📈 **Resume Scoring**: Comprehensive 0-100 scoring system
- 🤖 **AI Recommendations**: Smarter suggestions using advanced NLP
- 📊 **Comparison Tool**: Compare multiple candidates side-by-side
- 🎨 **Resume Builder**: Generate optimized resumes based on analysis

## 🤝 Contributing

Found a bug? Have a cool idea? Want to make ShadowSearch even better?

1. Fork the repository
2. Create your feature branch
3. Make your awesome changes
4. Test everything thoroughly
5. Submit a pull request

**Created with ❤️ by Shivam Dubey**

## 🙏 Acknowledgments

Thanks to the amazing open-source community for tools like:
- **NLTK** - Natural Language Processing
- **spaCy** - Advanced NLP capabilities
- **Rich** - Beautiful terminal formatting
- And all the contributors who make development easier!

---

**⭐ If ShadowSearch helped you, please give it a star! It means the world to me and helps others discover this tool.**

---

*"Every resume tells a story. ShadowSearch helps you read between the lines."* - Shivam Dubey