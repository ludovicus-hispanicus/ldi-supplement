# -*- coding: utf-8 -*-
"""Recompute the numbers the paper gives in its running text but in no table.

    python reproduce_text.py

reproduce_tables.py prints the tables; this prints the rest: the worked
example, the index by discipline and period, the effect of ina/ana by period,
and the shares of restored signs and particles. Each block names the place in
the paper it belongs to.
"""
import sys

import compute_ratios as C
import reproduce_tables as R

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')


def main():
    every_omen, words, signs, preserved = R.load()
    order = R.ORDER

    R.head('The worked example: Summa Alu Tablet 1, omen 18', 'sec. The Logogram Density Index')
    omen = words[(words.filename == 'SummaAlu.01.txt') & (words.omen_id == '18')]
    omen_signs = signs[(signs.filename == 'SummaAlu.01.txt') & (signs.omen_id == '18')]
    graded = R.macro_micro(R.word_degrees(omen_signs).assign(k=1), ['k']).iloc[0]
    value, _, n = C.ldi(omen)
    print(f'  bin {value:.3f} ({round(value * n)} of {n} words) | '
          f'macro {graded.macro:.3f} | micro {graded.micro:.3f}')

    R.head('The index by discipline and period (bin)', 'sec. Results')
    print(f'  {"discipline":<22}' + ''.join(f'{p.split()[0]:>8}' for p in order) + f'{"Mid->Neo":>10}')
    for genre in R.DISCIPLINE:
        vals = [C.ldi(words[(words.genre == genre) & (words.era == e)])[0] for e in order]
        print(f'  {genre:<22}' + ''.join(f'{v:>8.3f}' for v in vals) + f'{vals[2] - vals[1]:>+10.3f}')

    R.head('ina and ana counted as logographic: the change by period', 'sec. The Spread')
    for e in order:
        change = C.ldi(words[words.era == e], monogram_as_log=True)[0] - C.ldi(words[words.era == e])[0]
        print(f'  {e:<16}{change:>+8.4f}')

    R.head('Restored signs and particles', 'sec. Opening Particles; Limitations')
    full = words.groupby('filename').apply(lambda f: C.ldi(f)[2])
    kept = preserved.groupby('filename').apply(lambda f: C.ldi(f)[2])
    share = (1 - kept.reindex(full.index).fillna(0) / full) * 100
    era_of = words.groupby('filename').era.first()
    print(f'  restored share of the scored signs, whole corpus: '
          f'{100 * (1 - C.ldi(preserved)[2] / C.ldi(words)[2]):.1f} %')
    print(f'  per text: median {share.median():.1f} %, '
          f'quartiles {share.quantile(.25):.1f} to {share.quantile(.75):.1f} %')
    for e in order:
        print(f'    median, {e:<16}{share[era_of == e].median():>6.1f} %')
    rank = int(share.rank(ascending=False)['BM.121034.txt'])
    print(f'  BM 121034: {share["BM.121034.txt"]:.1f} %, rank {rank} of {len(share)}')

    def particle_omens(frame):
        p = frame[frame.token.isin(C.LOGOGRAM_PARTICLES) & (frame.type == 'logogram')]
        return set(zip(p.filename, p.omen_id))
    with_particle = particle_omens(words)
    only_restored = with_particle - particle_omens(preserved)
    print(f'  omens with a logographic particle: {len(with_particle)}, the particle restored in '
          f'{len(only_restored)} = {100 * len(only_restored) / len(with_particle):.1f} %')


if __name__ == '__main__':
    main()
