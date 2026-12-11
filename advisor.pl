% We will assert facts from Python like: marks(75), attendance(80)

% Rules for category
category(excellent) :- marks(M), M >= 80.
category(average) :- marks(M), M >= 50, M < 80.
category(needs_improvement) :- marks(M), M < 50.

attendance_status(good) :- attendance(A), A >= 75.
attendance_status(low) :- attendance(A), A < 75.

% Final Advice Rules - Very easy to understand
final_advice('Excellent! Keep it up and aim for topper!', excellent) :-
    category(excellent), attendance_status(good).

final_advice('Good marks but attend more classes', excellent_low_att) :-
    category(excellent), attendance_status(low).

final_advice('You are average, work harder to become excellent', average) :-
    category(average), attendance_status(good).

final_advice('Study more and improve attendance', average_low) :-
    category(average), attendance_status(low).

final_advice('Need serious improvement in study', poor) :-
    category(needs_improvement), attendance_status(good).

final_advice('Critical: Low marks + Low attendance. Meet your teacher', critical) :-
    category(needs_improvement), attendance_status(low).