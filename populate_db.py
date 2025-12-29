import os
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'quiz_project.settings')
django.setup()

from quiz.models import Question, Choice

def add_questions():
    # List of questions and answers
    quiz_data = [
        {
            "question": "What is the capital of Italy?",
            "choices": [
                ("Rome", True),
                ("Paris", False),
                ("Madrid", False),
                ("Berlin", False)
            ]
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "choices": [
                ("Earth", False),
                ("Mars", True),
                ("Jupiter", False),
                ("Venus", False)
            ]
        },
        {
            "question": "What is 5 + 7?",
            "choices": [
                ("10", False),
                ("12", True),
                ("15", False),
                ("14", False)
            ]
        },
        {
            "question": "Who wrote 'Hamlet'?",
            "choices": [
                ("Charles Dickens", False),
                ("J.K. Rowling", False),
                ("William Shakespeare", True),
                ("Mark Twain", False)
            ]
        }
    ]

    print("Adding questions...")
    
    for item in quiz_data:
        # Create Question
        q = Question.objects.create(text=item["question"])
        print(f"Created Question: {q.text}")
        
        # Create Choices
        for choice_text, is_correct in item["choices"]:
            Choice.objects.create(question=q, text=choice_text, is_correct=is_correct)
    
    print("----------------------")
    print("Database successfully populated!")

if __name__ == '__main__':
    add_questions()