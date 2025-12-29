from django.shortcuts import render
from .models import Question

def quiz_view(request):
    if request.method == 'POST':
        questions = Question.objects.all()
        score = 0
        total = 0
        results = []

        for q in questions:
            total += 1
            # Get the selected choice ID from the HTML form
            selected_choice_id = request.POST.get(str(q.id))
            
            correct_choice = None
            for choice in q.choices.all():
                if choice.is_correct:
                    correct_choice = choice
            
            if selected_choice_id:
                selected_choice = q.choices.get(id=selected_choice_id)
                if selected_choice.is_correct:
                    score += 1
                results.append({
                    'question': q.text,
                    'selected': selected_choice.text,
                    'correct': correct_choice.text,
                    'is_correct': selected_choice.is_correct
                })
            else:
                results.append({
                    'question': q.text,
                    'selected': "None",
                    'correct': correct_choice.text,
                    'is_correct': False
                })

        context = {
            'score': score,
            'total': total,
            'results': results
        }
        return render(request, 'quiz/result.html', context)

    # If method is GET, show the quiz
    questions = Question.objects.all()
    return render(request, 'quiz/home.html', {'questions': questions})