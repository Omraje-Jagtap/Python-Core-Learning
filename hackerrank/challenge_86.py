'''Task:

 - Let's dive into decorators! You are given N mobile numbers. 
   Sort them in ascending order then print them in the standard format shown below:

    - +91 xxxxx xxxxx

 - The given mobile numbers may have +91,91 or 0 written before the actual 10 digit number. 
    Alternatively, there may not be any prefix at all.

Input Format:

 - The first line of input contains an integer N, the number of mobile phone numbers.
 - N lines follow each containing a mobile number.

Output Format:

 - Print N mobile numbers on separate lines in the required format.

Sample Input:

3
07895462130
919875641230
9195969878

Sample Output:

+91 78954 62130
+91 91959 69878
+91 98756 41230


'''

def wrapper(f):
    def fun(l):
        f([f"+91 {num[-10:-5]} {num[-5:]}" for num in l])
    return fun

@wrapper
def sort_phone(l):
    print(*sorted(l), sep='\n')

if __name__ == '__main__':
    l = [input() for _ in range(int(input()))]
    sort_phone(l) 



# optional program without wrapper

'''def Standardize_mobile_no(phone_num):

    phone_first_5 = []
    phone_last_5 = []
    for i in range(len(phone_num)):

        if phone_num[i][:3] == '+91':
            phone_first_5.append(phone_num[i][3:8])
            phone_last_5.append(phone_num[i][-5:])

        elif phone_num[i][:2] == '91' and len(phone_num[i]) > 10:
            phone_first_5.append(phone_num[i][2:7])
            phone_last_5.append(phone_num[i][-5:])

        elif phone_num[i][0] == '0' and len(phone_num[i]) > 10:
            phone_first_5.append(phone_num[i][1:6])
            phone_last_5.append(phone_num[i][-5:])

        else:
            phone_first_5.append(phone_num[i][:5])
            phone_last_5.append(phone_num[i][-5:])

    formatted = [f"+91 {phone_first_5[i]} {phone_last_5[i]}" for i in range(len(phone_num))]
    formatted.sort()

    sorted_first_5 = []
    sorted_last_5 = []
    for num in formatted:
        parts = num.split()
        sorted_first_5.append(parts[1])
        sorted_last_5.append(parts[2])

    return sorted_first_5, sorted_last_5

N = int(input())

phone_no = []
for i in range(N):

    phone_num = input()
    phone_no.append(phone_num)

x, y = Standardize_mobile_no(phone_no)

for i in range(len(x)):
    print("+91", x[i], y[i])

'''