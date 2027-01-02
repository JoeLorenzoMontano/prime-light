import TenData
namespace PrimeLight.Extension
def partE1 := decode (include_str "../data/E1.txt")
theorem okE1 : partE1.all testTen = true := by native_decide
end PrimeLight.Extension
