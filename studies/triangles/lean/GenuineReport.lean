import GenuinePart0
import GenuinePart1
import GenuinePart2
import GenuinePart3
import GenuinePart4
import GenuinePart5
import GenuinePart6
import GenuinePart7
import GenuinePart8
import GenuinePart9
import GenuinePart10
import GenuinePart11
import GenuinePart12
import GenuinePart13
import GenuinePart14
import GenuinePart15
namespace PrimeLight.GenuineData
open PrimeLight.Genuine
def sample : List Row := rows0 ++ rows1 ++ rows2 ++ rows3 ++ rows4 ++ rows5 ++ rows6 ++ rows7 ++ rows8 ++ rows9 ++ rows10 ++ rows11 ++ rows12 ++ rows13 ++ rows14 ++ rows15
theorem result : Report sample 2048 4715 10922 1839 :=
  of_checks (by simp only [sample, List.all_append, ok0, ok1, ok2, ok3, ok4, ok5, ok6, ok7, ok8, ok9, ok10, ok11, ok12, ok13, ok14, ok15, Bool.and_true]) (by native_decide)
#print axioms result
end PrimeLight.GenuineData
