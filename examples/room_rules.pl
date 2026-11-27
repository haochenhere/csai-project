% DLLM guide sections 2.1-2.3: facts, rules and queries.
% Paste this whole file into the program pane (left) of SWISH: https://swish.swi-prolog.org
% Type a query in the bottom-right pane (end it with a full stop) and press Run!

% --- Section 2.1: facts state single cases; a rule covers many cases ---
enrolled(mina, ai101).
enrolled(lee, ai101).
enrolled(sam, bio200).
taught_in(ai101, room2).

can_read_notes(X) :- enrolled(X, ai101).      % IF enrolled(X, ai101) THEN can_read_notes(X)

% --- Section 2.3: R1 and R2 for one learner and one room ---
wants(mina, quiet).
studies(mina, solo).
open(room_a).

suitable(P) :- wants(P, quiet), studies(P, solo).    % R1: quiet AND solo -> suitable
recommend(P, R) :- suitable(P), open(R).             % R2: suitable AND open -> recommend

% Queries to try (one at a time):
%   enrolled(mina, ai101).
%   enrolled(ai101, mina).
%   can_read_notes(Who).
%   can_read_notes(sam).
%   recommend(mina, Room).
%   open(room_b).
