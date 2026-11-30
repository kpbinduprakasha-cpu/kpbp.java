a=int(input())
for i in range(0,a):
    row_output=""
    seq_num=a-i
    while seq_num>0:
        row_output+=str(seq_num)
        seq_num-=1
    print(row_output)