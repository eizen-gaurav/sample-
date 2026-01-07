# list_a1 = [1, 2, None, 4, "5", 6]
# for i in range(0, len(list_a1)):
#     if type(list_a1[i]) == str:
#         list_a1[i] = int(i)

# for i in list_a1:
#     print(type(i))

" THis is just a simple exercise that i do to show up everyday"
def list_cleanup(list_a):

    for i in range(0, len(list_a)):
        if type(list_a[i]) == str:
            try:    
                list_a[i] = int(list_a[i])
    
            except ValueError as e:
                print(f'Error: for{list_a[i]} this value {e} is invalit input, enter a whole number')

            except ZeroDivisionError as e:
                 print(f'Error: for {list_a[i]} {e} cant divide by zero')
    print(list_a)     

list_cleanup([1, 2/0, None, 'h', "5", 6])

        