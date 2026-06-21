print('This is my very cool quiz ( ◡̀_◡́)ᕤ')
breaker=False
score=0
q_=3
q=False
w_=3
w=False
e_=3
e=False
r_=3
r=False
t_=3
t=False
y_=3
y=False
u_=3
u=False
i_=3
i=False
o_=3
o=False
p_=3
p=False

while True:
    if breaker==True:
        break
    while q==False:
        if q_==0:
            break
        q1=input('\nQuestion 1: Who won the 2025 men\'s Ballon D\'or? ').lower()
        if q1=='dembele' or q1=='ousmane dembele':
            print('Correct!')
            q=True
        else:
            q_-=1
            print('Incorrect',str(q_),'tries remain')
    if q_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True

breaker=False

while True:
    if breaker==True:
        break
    while w==False:
        if w_==0:
            break
        q2=input('\nQuestion 2: Which player scored the fastest hat-trick in the Premier League? ').lower()
        if q2=='mane' or q2=='sadio mane':
            print('Correct!')
            w=True
        else:
            w_-=1
            print('Incorrect',str(w_),'tries remain')
    if w_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True

breaker=False

while True:
    if breaker==True:
        break
    while e==False:
        if e_==0:
            break
        q3=input('\nQuestion 3: Which club won the 2022 Champion\'s League? ').lower()
        if q3=='real madrid' or q3=='real madrid cf':
            print('Correct!')
            e=True
        else:
            e_-=1
            print('Incorrect',str(e_),'tries remain')
    if e_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True

breaker=False

while True:
    if breaker==True:
        break
    while r==False:
        if r_==0:
            break
        q4=input('\nQuestion 4: Who is the Premier League top scorer? ').lower()
        if q4=='shearer' or q4=='alan shearer':
            print('Correct!')
            r=True
        else:
            r_-=1
            print('Incorrect',str(r_),'tries remain')
    if r_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True

breaker=False

# Question 5
while True:
    if breaker==True:
        break
    while t==False:
        if t_==0:
            break
        q5=input('\nQuestion 5: Who won the 2018 FIFA World Cup? ').lower()
        if q5=='france':
            print('Correct!')
            t=True
        else:
            t_-=1
            print('Incorrect',str(t_),'tries remain')
    if t_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True


breaker=False

# Question 6
while True:
    if breaker==True:
        break
    while y==False:
        if y_==0:
            break
        q6=input('\nQuestion 6: Who holds the record for most Champions League goals? ').lower()
        if q6=='ronaldo' or q6=='cristiano ronaldo':
            print('Correct!')
            y=True
        else:
            y_-=1
            print('Incorrect',str(y_),'tries remain')
    if y_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True


breaker=False

# Question 7
while True:
    if breaker==True:
        break
    while u==False:
        if u_==0:
            break
        q7=input('\nQuestion 7: Which country has won the most World Cups? ').lower()
        if q7=='brazil':
            print('Correct!')
            u=True
        else:
            u_-=1
            print('Incorrect',str(u_),'tries remain')
    if u_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True


breaker=False

# Question 8
while True:
    if breaker==True:
        break
    while i==False:
        if i_==0:
            break
        q8=input('\nQuestion 8: What club does Lionel Messi currently play for? ').lower()
        if q8=='inter miami' or q8=='inter miami cf':
            print('Correct!')
            i=True
        else:
            i_-=1
            print('Incorrect',str(i_),'tries remain')
    if i_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True


breaker=False

# Question 9
while True:
    if breaker==True:
        break
    while o==False:
        if o_==0:
            break
        q9=input('\nQuestion 9: Which club has the most Premier League titles? ').lower()
        if q9=='manchester united' or q9=='man united' or q9=='man utd':
            print('Correct!')
            o=True
        else:
            o_-=1
            print('Incorrect',str(o_),'tries remain')
    if o_==0:
        print('\nUnlucky, next question!')
        breaker=True
    else:
        print('\nNice job! Next question!')
        score+=1
        breaker=True


breaker=False

# Question 10
while True:
    if breaker==True:
        break
    while p==False:
        if p_==0:
            break
        q10=input('\nQuestion 10: Who won the super Ballon D\'or? ').lower()
        if q10=='alfredo di stefano' or q10=='di stefano':
            print('Correct!')
            p=True
        else:
            p_-=1
            print('Incorrect',str(p_),'tries remain')
    if p_==0:
        print('\nUnlucky, quiz completed!')
        breaker=True
    else:
        print('\nNice job! Quiz completed!')
        score+=1
        breaker=True

print('\nYour final score is:', score, '/ 10')
print('\nWell done!')



    
