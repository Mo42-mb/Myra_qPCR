# This script is used to transfer liquid between two nodes #

# Define Parameters and Configure Deckware
transferVolume_primers = 8
transferVolume_cDNA = 2

def generateOperations():
  myra.LoadWasteTub("Myra Standard Waste Tub (Waste Socket)", "Waste")
  myra.LoadPlate("Myra 384 Well Tips", "A")

# Define solutions
mpblock = myra.LoadPlate("Myra Multipurpose Loading Block", "B")
primer1 = mpblock.AllocateLiquidNode("primer1", "Generic 1.5 mL Flip Cap Tube")
primer2 = mpblock.AllocateLiquidNode("primer2", "Generic 1.5 mL Flip Cap Tube")
primer3 = mpblock.AllocateLiquidNode("primer3", "Generic 1.5 mL Flip Cap Tube")
HK1 = mpblock.AllocateLiquidNode("HK1", "Generic 0.2 mL PCR Tube")

samplePlate = myra.LoadPlate("MicroAmp 96 Well PCR Plate", "D")
plateNode_primer1 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["primers_robot"]) for sample in samples.Valid if sample["primers_robot"] == "primer1"]
plateNode_primer2 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["primers_robot"]) for sample in samples.Valid if sample["primers_robot"] == "primer2"]
plateNode_primer3 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["primers_robot"]) for sample in samples.Valid if sample["primers_robot"] == "primer3"]
plateNode_HK1 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["primers_robot"]) for sample in samples.Valid if sample["primers_robot"] == "HK1"]

# Operations
myra.TransferLiquid(primer1, plateNode_primer1, transferVolume_primers, maxTipReuseCount = 12)
myra.TransferLiquid(primer2, plateNode_primer2, transferVolume_primers, maxTipReuseCount = 12)
myra.TransferLiquid(primer3, plateNode_primer3, transferVolume_primers, maxTipReuseCount = 12)
myra.TransferLiquid(HK1, plateNode_HK1, transferVolume_primers, maxTipReuseCount = 12)
