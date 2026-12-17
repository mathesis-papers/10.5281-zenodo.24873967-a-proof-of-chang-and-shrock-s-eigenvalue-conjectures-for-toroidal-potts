# A proof of Chang and Shrock's eigenvalue conjectures for toroidal Potts strips

Haobo Ma and Wenlin Zhang · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Build the note with `tectonic note.tex` (Tectonic 0.17.0), or run `pdflatex note.tex` twice. The bibliography is part of `note.tex`.

Run `python3 verify.py` to compare all nine width-two matrix entries with equation (6.2) of [Chang and Shrock](https://arxiv.org/abs/cond-mat/0506274v1), check the width-two determinant specialization, and test the integer polynomial coefficients for the square singleton vector at widths 2–6, the honeycomb singleton vector at widths 2, 4, and 6, and the square pair vector at widths 3–6. `verification.txt` lists the expected output. The note gives the all-width arguments.

[ChangShrockToroidalSquare.result](https://github.com/the-omega-institute/trureturing/blob/92de86888730265f84e24d28bdb67546c543a966/D5/S3/StatisticalMechanics/Potts/ChangShrockToroidalSquare.lean#L61) proves the square eigenvalue \(v^{L-1}(v+q)\) for \(L\ge2\); [ChangShrockToroidalHoneycomb.result](https://github.com/the-omega-institute/trureturing/blob/92de86888730265f84e24d28bdb67546c543a966/D5/S3/StatisticalMechanics/Potts/ChangShrockToroidalHoneycomb.lean#L285) proves the honeycomb eigenvalue \(v^{2(L-1)}(v+q)^2\) for even \(L\ge2\). The square pair-vector eigenvalue, the comparison with the source's transfer convention, and the conversion to Tutte variables are written arguments.
