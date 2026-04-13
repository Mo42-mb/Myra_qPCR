# This script is used to transfer liquid between two nodes #

# Define Parameters and Configure Deckware
transferVolume_primers = 8
transferVolume_cDNA = 2

def generateOperations():
  myra.LoadWasteTub("Myra Standard Waste Tub (Waste Socket)", "Waste")
  myra.LoadPlate("Myra 384 Well Tips", "A")

# Define solutions
mpblock = myra.LoadPlate("Myra Multipurpose Loading Block", "B")
DNA1 = mpblock.AllocateLiquidNode("cDNA1", "Generic 1.5 mL Flip Cap Tube")
DNA2 = mpblock.AllocateLiquidNode("cDNA2", "Generic 1.5 mL Flip Cap Tube")
DNA3 = mpblock.AllocateLiquidNode("cDNA3", "Generic 1.5 mL Flip Cap Tube")
DNA4 = mpblock.AllocateLiquidNode("cDNA4", "Generic 1.5 mL Flip Cap Tube")
DNA5 = mpblock.AllocateLiquidNode("cDNA5", "Generic 1.5 mL Flip Cap Tube")
DNA6 = mpblock.AllocateLiquidNode("cDNA6", "Generic 1.5 mL Flip Cap Tube")
minusRT = mpblock.AllocateLiquidNode("minusRT", "Generic 1.5 mL Flip Cap Tube")
H2O = mpblock.AllocateLiquidNode("H2O", "Generic 1.5 mL Flip Cap Tube")

samplePlate = myra.LoadPlate("MicroAmp 96 Well PCR Plate", "D")
plateNode_1 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["cDNA_robot"]) for sample in samples.Valid if sample["cDNA_robot"] == "cDNA1"]
plateNode_2 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["cDNA_robot"]) for sample in samples.Valid if sample["cDNA_robot"] == "cDNA2"]
plateNode_3 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["cDNA_robot"]) for sample in samples.Valid if sample["cDNA_robot"] == "cDNA3"]
plateNode_4 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["cDNA_robot"]) for sample in samples.Valid if sample["cDNA_robot"] == "cDNA4"]
plateNode_5 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["cDNA_robot"]) for sample in samples.Valid if sample["cDNA_robot"] == "cDNA5"]
plateNode_6 = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["cDNA_robot"]) for sample in samples.Valid if sample["cDNA_robot"] == "cDNA6"]
plateNode_minusRT = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["cDNA_robot"]) for sample in samples.Valid if sample["cDNA_robot"] == "minusRT"]
plateNode_H2O = [samplePlate.Well[sample["Well Index"]].AllocateLiquidNode(sample["cDNA_robot"]) for sample in samples.Valid if sample["cDNA_robot"] == "H2O"]


# Operations
myra.TransferLiquid(DNA1, plateNode_1, transferVolume_cDNA, maxTipReuseCount = 1)
myra.TransferLiquid(DNA2, plateNode_2, transferVolume_cDNA, maxTipReuseCount = 1)
myra.TransferLiquid(DNA3, plateNode_3, transferVolume_cDNA, maxTipReuseCount = 1)
myra.TransferLiquid(DNA4, plateNode_4, transferVolume_cDNA, maxTipReuseCount = 1)
myra.TransferLiquid(DNA5, plateNode_5, transferVolume_cDNA, maxTipReuseCount = 1)
myra.TransferLiquid(DNA6, plateNode_6, transferVolume_cDNA, maxTipReuseCount = 1)
myra.TransferLiquid(minusRT, plateNode_minusRT, transferVolume_cDNA, maxTipReuseCount = 1)
myra.TransferLiquid(H2O, plateNode_H2O, transferVolume_cDNA, maxTipReuseCount = 1)
