# -*- coding: utf-8 -*-
"""Compute the polkadot score for Angelica's dress."""

ART = """              ,   ,-',
        ,', ,'  ','  ,'   ÅÑGË£ÏÇÄ †(–)Ë ßRÄ†
      '-',  '      ,'
          ' -,    ',
              ' -, ',                                         , - - -,
             ('''''' ®'''''''')                        ,,,,,    ,-' -,''''''''',
              ` ~„''`„~ '                          ',  ,', -' , -,'' ''''''''',
                  "„  " - „                   „ - ",®,-'     `~~' '''''''
                 „"         " „         „ - "      ,',,,',
               „-" " " " " " " ~~~~~~" - „       ,'
            „" –,'' ~ ,       • ; •          "      "„
            \"\"\"\";      ' - , ,  ; , , , - '' ' ' -,_ ', ',
           , -' ' ',           ,'    ,'             ',~', ',
         ,'         ' - , ,()' /\\    ',          (),'¯ ,'   `¸`;
         ',                            ` ` ` ` ` `      ,-,,,-'
           '-,                                  ,¬  ,-'
              ' -, ~            ~~~~~~' ' ` ,-'
                  `~-,,,,,,,      ,,,,,,,,,,-~'
      ('('('(,,,              ;    ;                •Å(V)åö•
       '-, '-,'''      ,-';`,`'ˆˆˆˆˆ ,' ;' ' -,           •97•
         ;¯ ;      ;  ;  ', ; ; ,'  ;  ‚¸  ' -,        •••
         ;   ;     ;       '''''''''''    ``'-,',  ,'
         ;   ;, -¬;    O   O   O  O   '-',,,,,,,,,,,,
         ;        ;  O   O     O O    O  ,'     O     ,'
          ' - - ' `;    O        O  O    O   O    ,'
               ,-'   O    O    O  O      O    O   ,'
            ,-' O O  O   O        O        O ,'
         ,-'   O      O   O   O     O  O     ,'
      ,-'  O    O    O  O   O   O O O   O,-'-,
       ``¬ -,,,,,,,-¬~,~~~~~~~~~--',)  (' -,
                    ',   (',                     ' -,    '-,
                     ',)  (',                        `-,)  ' -,
                      ',    ',                           `-,  ,',-----,
                       ',)   ;                              `\\,- ---'
                   ¸,,,,'‡  (;
                  (¸,,,,,';_'\\ ßy §(V)òó†(–)775 ™
"""

import re

LIP_CHAR = "~"            # ~ — Angelica's lips
PUPIL_CHARS = ("(", ")")  # ( and ) — Angelica's pupils
POLKADOT_CHAR = "O"       # the polkadots on the dress


def computePolkadotScore(art: str = ART) -> int:
    """Compute the polkadot score per the rules:

        outside_count + inside_count * pupil_char_count

    where `inside`/`outside` is determined by each polkadot's column relative
    to the columns spanned by Angelica's lips.
    """
    lines = art.split("\n")

    # Locate Angelica's lips line. It is the unique line that has an isolated
    # ~ followed by spaces and then a contiguous run of ~ (e.g. "~   ~~~~~~").
    # The lips are ONLY the contiguous run -- the isolated ~ is not a lip.
    lip_line = next(
        (line for line in lines if re.search(r"~ +~~+", line)),
        None,
    )
    if lip_line is None:
        raise ValueError("Could not find Angelica's lips line.")
    # Take the longest contiguous ~ run on the lip line as the mouth.
    lip_run = max(re.finditer(r"~+", lip_line), key=lambda m: len(m.group()))
    lip_start_x = lip_run.start()
    lip_end_x = lip_run.end() - 1

    # Locate Angelica's pupils line. It is the unique line containing two `()`
    # eye glyphs. Both `(` and `)` count as pupil characters, so both pupils
    # together are represented by 4 characters.
    pupil_line = next(
        (line for line in lines if line.count("()") >= 2),
        None,
    )
    if pupil_line is None:
        raise ValueError("Could not find Angelica's pupils line.")
    pupil_char_count = sum(1 for ch in pupil_line if ch in PUPIL_CHARS)

    # Tally polkadots, splitting by whether they fall in the lip column range.
    inside = 0
    outside = 0
    for line in lines:
        for col, ch in enumerate(line):
            if ch == POLKADOT_CHAR:
                if lip_start_x <= col <= lip_end_x:
                    inside += 1
                else:
                    outside += 1

    return outside + inside * pupil_char_count


if __name__ == "__main__":
    score = computePolkadotScore()
    print(f"Polkadot score: {score}")

    # Diagnostics so the math is easy to verify.
    lines = ART.split("\n")
    lip_line = next(line for line in lines if re.search(r"~ +~~+", line))
    lip_run = max(re.finditer(r"~+", lip_line), key=lambda m: len(m.group()))
    lip_start, lip_end = lip_run.start(), lip_run.end() - 1
    pupil_line = next(line for line in lines if line.count("()") >= 2)
    pupil_chars = sum(1 for ch in pupil_line if ch in PUPIL_CHARS)
    inside = outside = 0
    for line in lines:
        for c, ch in enumerate(line):
            if ch == POLKADOT_CHAR:
                if lip_start <= c <= lip_end:
                    inside += 1
                else:
                    outside += 1
    print(f"  lip line:  {lip_line!r}")
    print(f"  lip run:   {lip_run.group()!r} at columns {lip_start}..{lip_end}")
    print(f"  pupil chars: {pupil_chars}")
    print(f"  polkadots inside lips range: {inside}")
    print(f"  polkadots outside lips range: {outside}")
    print(f"  total polkadots: {inside + outside}")
