def solution(s):
    transform_count = 0
    removed_zeros = 0
    
    while s != "1":
        # 1. 제거할 '0'의 개수 누적
        zero_count = s.count("0")
        removed_zeros += zero_count
        
        # 2. '0'을 제거한 뒤의 길이 = '1'의 개수 (전체 길이 - 0의 개수)
        one_count = len(s) - zero_count
        
        # 3. 길이를 2진수 문자열로 변환 (bin() 결과의 '0b' 접두사 제거)
        s = bin(one_count)[2:]
        
        # 4. 변환 횟수 증가
        transform_count += 1
        
    return [transform_count, removed_zeros]
