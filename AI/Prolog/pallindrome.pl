reverse([], []).
reverse([H|T], R) :-
    reverse(T, RT),
    append(RT, [H], R).

append([], L, L).
append([H|T], L, [H|R]) :-
    append(T, L, R).

palindrome(L) :- reverse(L, L).