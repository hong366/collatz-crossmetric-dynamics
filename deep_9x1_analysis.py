"""Deep analysis of 9x+1 behavior"""
def v2(n):
    if n <= 0: return 0
    cnt = 0
    while n % 2 == 0: n //= 2; cnt += 1
    return cnt

print('=== 9x+1 Growth Analysis ===')
print()
print('v=1: (9c+1)/2 = ~4.5x growth')
print('v=2: (9c+1)/4 = ~2.25x growth')
print('v=3: (9c+1)/8 = ~1.125x growth')
print('v=4: (9c+1)/16 = ~0.56x contraction')
print('v=5: (9c+1)/32 = ~0.28x contraction')
print()
print('3x+1: v>=3 needed for contraction')
print('9x+1: v>=4 needed for contraction')
print('9x+1 needs HIGHER v to contract, making contraction rarer')
print()

# v distribution for 9x+1 (both residue classes)
print('--- v distribution for 9x+1 (c<20000) ---')
for mod_class in [1, 3]:
    v_counts = {}
    v_sum = 0
    total = 0
    for c in range(mod_class, 20001, 4):
        total += 1
        v = v2(9*c + 1)
        v_counts[v] = v_counts.get(v, 0) + 1
        v_sum += v
    print(f'  c%4={mod_class}: avg v={v_sum/total:.3f}')
    for v_val in sorted(v_counts.keys())[:8]:
        pct = 100 * v_counts[v_val] / total
        factor = (9.0 / (2**v_val))
        direction = 'GROWTH' if factor > 1 else 'CONTRACTION'
        print(f'    v={v_val}: {v_counts[v_val]:6d} ({pct:5.1f}%), factor={factor:.3f} ({direction})')

# Track sample orbits
print()
print('--- Sample 9x+1 orbits (c0 up to 47, max 200 steps) ---')
for c0 in [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 27, 31, 41, 47]:
    c = c0
    max_c = c
    v_total = 0
    v_count = 0
    for step in range(200):
        v = v2(9*c + 1)
        v_total += v
        v_count += 1
        c = (9*c + 1) >> v
        if c > max_c: max_c = c
        if c == 1 or c > 10**15:
            break
    avg_v = v_total / v_count if v_count > 0 else 0
    factor = (9.0 / (2**avg_v)) if avg_v > 0 else 9
    growth_str = f"avg growth factor = {factor:.3f}"
    print(f'c0={c0:3d}: max={max_c:20d}, last={c:20d}, steps={v_count:3d}, avg_v={avg_v:.2f}, {growth_str}')

print()
print('=== CONCLUSION ===')
print('9x+1 v=1 on c=1mod4: v_{n+1} = 1 + v2(81k+23)')
print('Expected v2(81k+23) ~ 1, so v_{n+1} ~ 2 typically')
print('Each v=1 chain exit gives 9/4 = 2.25x growth')
print('v>=3 needed for v2(81k+23) >= 2, which is rarer')
print('Net effect: MOST orbits grow explosively (divergent)')
print()
print('This is NOT bounded-non-convergent. It is DIVERGENT.')