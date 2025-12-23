if __name__  =='__main__':
    l1 = [10,20,30,40,50]
    for i in l1:
        print(i, end='\t')
    for index in l1:
        print(f'\n索引是{l1.index(index)},值是{index}')
        
    t1 = (10,20,30)
    i1 = iter(t1)
    print(next(i1))