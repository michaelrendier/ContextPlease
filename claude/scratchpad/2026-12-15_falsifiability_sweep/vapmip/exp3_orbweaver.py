"""What does the scaled orbweaver bench say, and does it depend on the prompt? Read-only run of VAPMIP/scaled_boxkite_orbweaver_monad.py (the Nov 25 rebuild)."""
import sys, random
sys.path.insert(0, '/home/rendier/Projects/ThePlace/VAPMIP')
import sedenion_window as SW, scaled_boxkite_orbweaver_monad as S, responder as R
bg = R.default_bigram()
def run(t):
    w = SW.SedenionWindow(bg, web=True); w.read(t); m = S.ScaledOrbWeaverMonad(w); c = m.compose(t); return c, m.audit(c)
T2 = "Why does the bridge keep breaking when the river floods the valley and the farmers rebuild the road every spring?"
words = T2.split(); random.Random(3).shuffle(words)
tests = {'T2 (question about a bridge and a river)': T2,
         'T2 words shuffled': ' '.join(words),
         'dog bites man': 'The dog bites the man.', 'man bites dog': 'The man bites the dog.',
         'priest and prayer': 'The priest read the prayer for the congregation in the temple.',
         'market and stock': 'The stock market fell sharply on Monday because the bank raised interest.',
         'nonsense': 'Florp quibbled the zint and blorked wumble.'}
for k, t in tests.items():
    c, a = run(t)
    print('==', k); print('   prompt :', t); print('   reply  :', c.text[:300]); print('   directions', c.plan['directions'], 'turbulent', c.plan['turbulent'], 'audit all true:', all(a.values()))
