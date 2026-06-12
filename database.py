import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

# Users Table
conn.execute('''
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

# Questions Table
conn.execute('''
CREATE TABLE IF NOT EXISTS questions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    option1 TEXT,
    option2 TEXT,
    option3 TEXT,
    option4 TEXT,
    answer TEXT,
    level INTEGER
)
''')

# Sample Questions
conn.execute("""
INSERT INTO questions
(question, option1, option2, option3, option4, answer)
VALUES
(
'What is the capital of India?',
'Mumbai',
'Delhi',
'Kolkata',
'Chennai',
'Delhi'
)
""")

conn.execute("""
INSERT INTO questions
(question, option1, option2, option3, option4, answer)
VALUES
(
'Which language is used with Flask?',
'Java',
'Python',
'C++',
'PHP',
'Python'
)
""")

conn.execute("""
INSERT INTO questions
(question, option1, option2, option3, option4, answer)
VALUES
(
'Who is known as Father of Computer?',
'Newton',
'Charles Babbage',
'Edison',
'Tesla',
'Charles Babbage'
)
""")

conn.execute("""
INSERT INTO questions
(question, option1, option2, option3, option4, answer)
VALUES
(
'2 + 2 = ?',
'3',
'4',
'5',
'6',
'4'
)
""")

questions = [

# Chemistry
("What is the chemical symbol of Gold?","Au","Ag","Fe","Cu","Au"),
("Water formula is?","H2O","CO2","O2","NaCl","H2O"),
("Which gas is essential for breathing?","Nitrogen","Hydrogen","Oxygen","Helium","Oxygen"),
("pH value of pure water is?","5","6","7","8","7"),
("Chemical symbol of Sodium?","So","Sd","Na","S","Na"),
("Which acid is present in lemon?","Citric Acid","Sulfuric Acid","Nitric Acid","Acetic Acid","Citric Acid"),
("Chemical formula of common salt?","NaCl","KCl","CaCl2","NaOH","NaCl"),
("Which gas is used in balloons?","Oxygen","Nitrogen","Helium","Carbon Dioxide","Helium"),
("Chemical symbol of Iron?","Ir","Fe","In","Io","Fe"),
("Who is known as Father of Modern Chemistry?","Newton","Dalton","Lavoisier","Bohr","Lavoisier"),

# Mathematics
("What is 15 × 4?","60","50","45","55","60"),
("Square root of 144?","10","11","12","13","12"),
("Value of π approximately?","3.14","2.14","4.13","3.41","3.14"),
("What is 25% of 200?","25","40","50","75","50"),
("7² = ?","14","49","21","42","49"),
("What is 100 ÷ 4?","20","30","25","15","25"),
("Perimeter of a square with side 5 cm?","10","15","20","25","20"),
("What is 9 × 9?","72","80","81","90","81"),
("Cube of 3?","6","9","18","27","27"),
("What is 50 + 75?","115","120","125","130","125"),

# Indian GK
("Capital of India?","Mumbai","Delhi","Kolkata","Chennai","Delhi"),
("National Animal of India?","Lion","Tiger","Elephant","Leopard","Tiger"),
("National Bird of India?","Parrot","Sparrow","Peacock","Crow","Peacock"),
("Who was the first Prime Minister of India?","Gandhi","Nehru","Patel","Shastri","Nehru"),
("Which river is known as the Ganga of South India?","Krishna","Kaveri","Godavari","Narmada","Godavari"),
("National Flower of India?","Rose","Lotus","Sunflower","Lily","Lotus"),
("Which is the largest state in India by area?","Uttar Pradesh","Madhya Pradesh","Rajasthan","Maharashtra","Rajasthan"),
("India got independence in?","1945","1946","1947","1950","1947"),
("Currency of India?","Rupee","Dollar","Yen","Euro","Rupee"),
("National Anthem of India was written by?","Bankim Chandra","Rabindranath Tagore","Premchand","Sarojini Naidu","Rabindranath Tagore")

]

for q in questions:
    cursor.execute(
        """
        INSERT INTO questions
        (question, option1, option2, option3, option4, answer)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        q
    )

conn.commit()
conn.close()

print("Database Created Successfully")