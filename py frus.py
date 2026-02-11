if __name__ == '__main__':
    n = int(input())
    # Convert map object to a list, then to a set to remove duplicates
    # then back to a list so it can be sorted
    arr = map(int, input().split())
    
    unique_scores = sorted(list(set(arr)))
    
    # The runner-up is the second to last element in the sorted unique list
    print(unique_scores[-2])
