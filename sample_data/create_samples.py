import os

try:
    import docx
except ImportError:
    print("Please install python-docx first: pip install python-docx")
    exit()

os.makedirs("sample_resumes", exist_ok=True)

# Sample 1: John Doe
doc1 = docx.Document()
doc1.add_heading('John Doe - Profile', 0)
doc1.add_paragraph('Email: john.doe@example.com')
doc1.add_paragraph('Experience: \n5 years of experience as a software engineer at Tech Corp.')
doc1.add_paragraph('Skills: Python, FastAPI, React, JavaScript, AWS, SQL, Machine Learning')
doc1.add_paragraph('Education: \nB.Sc in Computer Science, State University.')
doc1.save('sample_resumes/John_Doe_Resume.docx')

# Sample 2: Alice Smith
doc2 = docx.Document()
doc2.add_heading('Alice Smith', 0)
doc2.add_paragraph('Email: alice.smith@example.com')
doc2.add_paragraph('Experience: \n3 years building robust web apps. I mainly work on frontend designs.')
doc2.add_paragraph('Skills: HTML, CSS, React, Vue, Design.')
doc2.add_paragraph('Education: \nMaster in Graphic Design, Design Institute.')
doc2.save('sample_resumes/Alice_Smith_Resume.docx')

# Sample 3: Bob Johnson
doc3 = docx.Document()
doc3.add_heading('Bob Johnson', 0)
doc3.add_paragraph('Email: bob.j@example.com')
doc3.add_paragraph('Experience: \n8 years as Data Scientist. Specialized in NLP.')
doc3.add_paragraph('Skills: Python, Machine Learning, Data Science, NLP, spaCy, PostgreSQL, Docker')
doc3.add_paragraph('Education: \nPh.D in Computer Science, Tech University.')
doc3.save('sample_resumes/Bob_Johnson_Resume.docx')

print("Sample resumes created successfully in 'sample_resumes' folder.")

with open('sample_jd.txt', 'w') as f:
    f.write("""Job Title: Senior Python AI Engineer
Description: We are looking for an experienced developer who can build scalable AI pipelines.
Required Skills: Python, FastAPI, PostgreSQL, Machine Learning, Docker, AWS
""")

print("Sample JD text created in 'sample_jd.txt'")
