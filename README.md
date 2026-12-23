This is a Student Management Mini Project developed using Python and FastAPI.
It helps to manage student details using REST API operations.
- Python
- FastAPI
- Uvicorn
- Pydantic
- Visual Studio Code
1. Add Student (POST)
2. View All Students (GET)
3. View Student by ID (GET)
4. Update Student Details (PUT)
5. Delete Student (DELETE)
```text
FastAPI-Student-Management/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```
Install the required packages:
```bash
pip install -r requirements.txt
```
```bash
uvicorn main:app --reload
```
Open this URL in your browser:
http://127.0.0.1:8000/docs
| Method | Endpoint | Operation |
|--------|----------|-----------|
| GET | /Student | View all students |
| GET | /Student/{student_id} | View student by ID |
| POST | /Student | Add student |
| PUT | /Student/{student_id} | Update student |
| DELETE | /Student/{student_id} | Delete student |
Student Mini Project
