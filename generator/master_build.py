import os, shutil
import common as cm
import builders as bd
import master_data as C
OUT = "/home/claude/out/SOW-Driven Outputs (Master)"
if os.path.exists(OUT): shutil.rmtree(OUT)
os.makedirs(OUT)
made = []
for fn, b in [("MASTER_01_Engagement_Roadmap.docx", bd.roadmap), ("MASTER_02_Hybrid_SDLC.docx", bd.sdlc), ("MASTER_03_Lifecycle_Management_Diagram.docx", bd.lifecycle),
              ("MASTER_04_Phase_Details_Directions_and_RACI.docx", bd.phase_details), ("MASTER_05_SLA_Matrix.xlsx", bd.sla_matrix), ("MASTER_06_Obligations_Register.xlsx", bd.register)]:
    made += b(C, OUT, fn)
print(made)
