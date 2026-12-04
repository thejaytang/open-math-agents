import json,re,collections
steps=json.load(open('open_steps.json'))
live=[x for x in steps if not x['anc_solved']]
def N(h): return re.sub(r'\s+',' ',h.split(':=',1)[-1]).strip()
P=collections.OrderedDict([
('A01',r'^∀ p e : ℕ, Nat\.Coprime \(1 \+ p \^ e\) \(p \^ e\)$'),
('A02',r'^∀ X p : ℕ, 0 < X % p → ¬ p ∣ X$'),
('A03',r'^∀ n p i : ℕ, n % p = i → \(n - i\) / p = n / p$'),
('A04',r'^∀ n p i : ℕ, i < p → i ≤ n → n % p = i → p ∣ n - i$'),
('A05',r'^∀ n p i : ℕ, i < p → i ≤ n → p ∣ n - i → n % p = i$'),
('A06',r'^∀ p m : ℕ, p\.Prime → ¬ p ∣ m → padicValNat p m = 0$'),
('A07',r'^∀ p m : ℕ, p\.Prime → ¬ p ∣ m → m\.factorization p = 0$'),
('A08',r'^∀ p m : ℕ, p\.Prime → (m\.factorization p = padicValNat p m|padicValNat p m = m\.factorization p)$'),
('A09',r'^∀ \(n : ℕ\) \(x : ℝ\), x ≤ \(n : ℝ\) ↔ ⌈x⌉₊ ≤ n$'),
('A10',r'^∀ \(n : ℕ\) \(x : ℝ\), 0 ≤ x → \(\(n : ℝ\) ≤ x ↔ n ≤ ⌊x⌋₊\)$'),
('A11',r'^∀ a B : ℕ, 2 \^ a \+ 1 ≤ B → a ≤ Nat\.log 2 B$'),
('A12',r'^∀ n B : ℕ, 0 < n → 2 \^ n\.factorization 2 ≤ B → n\.factorization 2 ≤ Nat\.log 2 B$'),
('A13',r'^∀ n : ℕ, 0 < n → 2 \^ padicValNat 2 n ∣ n ∧ 2 \^ padicValNat 2 n ≤ n$'),
('A14',r'^∀ n : ℕ, 0 < n → 2 \^ padicValNat 2 n ∣ n ∧ padicValNat 2 n = n\.factorization 2$'),
('A15',r'^∀ a : ℕ, 1 ≤ a → \(1 \+ 2 \^ a\)\.factorization 2 = 0 ∧ Odd \(2 \^ a \+ 1\)$'),
('A16',r'^∀ p : ℕ, p\.Prime → (\(\(p - 1\)\.factorial : ZMod p\) = -1|p ∣ Nat\.factorial \(p - 1\) \+ 1)$'),
('A17',r'^∀ S T : Set ℕ, S\.Finite → T ⊆ S → T\.Finite$'),
('A18',r'^∀ a b c : ℕ, b \^ 2 < a \* c → 2 \* b < c \+ a$'),
('A19',r'^∀ a b : ℕ, a < b → a\.Coprime b → \(b - a\)\.Coprime \(a \* b\)$'),
('A20',r'^\(∏ j ∈ Finset\.range 4, \(j ! : ℝ\) / \(j \+ 4\) !\) = \(24024 : ℝ\) / 16 !$'),
('A21',r'^∀ n : ℕ, 1 < n → n ≤ 11 → IsPrimePow n ∨ n = 6 ∨ n = 10$'),
('A22',r'^∀ \(A : Type\) \[AddCommGroup A\] \[Finite A\], Module\.rank ℤ A = 0$'),
('A23',r'^∀ \(s : ℕ → ℕ\), \(∀ j, ∃ q : ℕ, s j = q\^2 \* s \(j\+1\)\) → ∀ n, ∃ t : ℕ, s 0 = t\^2 \* s n$'),
('A24',r'^∀ p n j : ℕ, p\.Prime → 1 ≤ j → p \^ j ≤ 2 \* \(n % p \^ j\) → j ≤ Nat\.log p \(2 \* n\)$'),
('A25',r'^∀ n : ℕ, 5 ∣ n → n \^ 4 % 10000 = 0 ∨ n \^ 4 % 10000 = 625$'),
('A26',r'^∀ n : ℕ, Odd n → ∀ s ⊆ n\.divisors, ∑ d ∈ s, d ≠ 2$'),
('A27',r'^¬ ∃ x y z w : ℕ, 23 = x \^ 2 \+ y \^ 2 \+ z \^ 3 \+ w \^ 3$'),
('A28',r'^∀ a p : ℕ, p\.Prime → p ∣ 2\^a\+1 → ¬ 8 ∣ 1\+p$'),
('A29',r'^∀ s p : ℕ, p\.Prime → p ∣ 2 \^ \(2 \^ s\) \+ 1 → s ≤ p$'),
('A30',r'^∀ n : ℕ, ¬ IsSquare n → ∃ p : ℕ, p\.Prime ∧ Odd \(n\.factorization p\)$'),
('A31',r'^∀ k : ℕ, ∃ N : ℕ, ∀ n : ℕ, N ≤ n → primorial n \^ k < n !$'),
('A32',r'^∀ C : ℕ, ∃ m₀ : ℕ, ∀ m ≥ m₀, \(3 \* m \+ C\) \^ C ≤ 2 \^ m$'),
])
out=collections.OrderedDict((k,[]) for k in P)
for x in live:
    h=N(x['h'])
    for k,p in P.items():
        if re.match(p,h): out[k].append(dict(id=x['id'],blockers=len(x['blockers']),root=x['root'],h=h,sub=x['has_sub_reduction']))
for k,v in out.items(): print(k,len(v),v[0]['h'][:90] if v else 'NONE')
json.dump(out,open('cands.json','w'),ensure_ascii=False,indent=1)
print(sum(len(v) for v in out.values()))
