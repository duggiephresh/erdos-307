\\ q4_no3.gp -- mass threshold for |Q| = 4 without 3 in Q (NOTE-4.md section 6.2): the largest t = Sum_Q 1/q is at
\\ Q = {5, 7, 11, z}; prints [k, p] with k the least |P| allowed. Run at slack 1/z <= 10^-25 and at 10^-20 (z > 10^20
\\ holds for every k by C3). Run: gp -q q4_no3.gp  (seconds)
for(i=1,2, S=if(i==1,10^25,10^20); t=1/5+1/7+1/11+1/S; h=0; k=0; forprime(p=2,10^6,h+=ceil(S/p);k++;if(h+1>=S*(t+1/t),print([k-3,p]);break)))
quit;
