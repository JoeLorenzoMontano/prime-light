import TenData
namespace PrimeLight.Extension
def partE4 := decode (include_str "../data/E4.txt")
theorem okE4 : partE4.all testTen = true := by native_decide
end PrimeLight.Extension
