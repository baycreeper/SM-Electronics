# Calibration tables

VE (volumetric efficiency) and AFR (air–fuel ratio) exports. These are archived example and experimental maps, not validated engine calibrations.

| File | Original filename | Notes |
| --- | --- | --- |
| [experimental-afr-01.table](experimental-afr-01.table) | `chatafr1.table` | Experimental export |
| [experimental-ve-01.table](experimental-ve-01.table) | `chatve1.table` | Experimental export |
| [sample-afr.table](sample-afr.table) | `sampleafr.table` | Repeated 6500 RPM breakpoint; review required |
| [sample-afr.txt](sample-afr.txt) | `sampleafr.txt` | Repeated 6500 RPM breakpoint; review required |
| [sample-ve.table](sample-ve.table) | `sampleve.table` | Sample export |
| [sample-ve.txt](sample-ve.txt) | `sampleve.txt` | Legacy copy of corresponding .table |

The sample AFR .table and .txt copies are identical and contain a repeated 6500 RPM axis value. The sample VE files are also identical copies. Original values are intentionally retained: selecting a replacement breakpoint would require calibration context.

The [offline calibration audit](../../../tools/audit_calibration.py) reports structural issues without making changes.
