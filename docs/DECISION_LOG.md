# Decision Log
1. Keep runtime ownership at `mcore-ai-arena` (UID/GID 1003) on `MCORE-FDR-AIS-001`.
2. Reuse existing tunnel `mcore-ai-plane` (`391d621e-508e-428d-8a14-452db9e825e8`); never create new tunnels.
3. Preserve unrelated AIS001, AIS-PMSA-PMICS-DUCSE, and tunnel `78d7fa3b-c30b-44eb-a474-d3d0aa2d963d` workloads.
4. Keep Dhaka VPS migration prepared but blocked until all gates and explicit AIS authorization are met.
