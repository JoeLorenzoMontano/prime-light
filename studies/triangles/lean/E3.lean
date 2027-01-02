import TenData
namespace PrimeLight.Extension
def partE3 := decode (include_str "../data/E3.txt")
theorem okE3 : partE3.all testTen = true := by native_decide
end PrimeLight.Extension
