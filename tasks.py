tasks=input('Enter your tasks for today separeted by comma (,) : ').split(',')
tasks_done=[]
tasks_will_done=[]
for t in tasks :
    print('')
    print(t)
    print('')
    tasks_done_or_not=input(f'do you finish {t} already :').lower()
    if tasks_done_or_not == 'yes' :
        print ('nice job ✅')
        tasks_done.append(t)
    else :
        print('try not to put it of 💪 ')
        tasks_will_done.append(t)
    print('')
    print('------------------')
progress=input('do you want to see todays progress ').lower()

if progress == 'yes' :
    print('')
    print('*********** Tasks done ************')
    print(tasks_done)
    print('')
    print('*********** Tasks will done ************')
    print(tasks_will_done)
else :
    print("Okay, keep going! 🚀")
