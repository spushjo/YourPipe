# Making and sending

Summary: suppliers and contract data, and old journals. Making, sending and marking are in [A month](../../month.md#the-journal-and-its-marks).
Read this when: you write `first-day`.

A rule without a source is my own choice.

## Suppliers and contract data

- A keeper or administrator adds a **supplier** with a name and one of the published templates. One supplier serves any number of buildings of the organisation. The first version has one template (D-12), and it is chosen already.
- A supplier that is archived can't be chosen any more and stays where it was chosen. It doesn't come back; one with the same name can be added.
- A building gets a supplier and a **due day**, the day of the month on which the supplier wants the journal. Both may be missing. Without a supplier, the template marked as standard is used; without a due day there is no [reminder](../../told-unasked.md#the-reminder-before-the-date).
- **Contract data and device settings** are the fields that the template asks for: some for the building, some for the metering point. Values are texts of up to 200 characters. When a meter is replaced, the settings of its point stay. If its newest meter was added after they were last saved, the answer says `to_check`, and the page asks to check them until they are saved again, changed or not. Serial number and model come from the meter.
- What is empty is listed on the page of the period before closing, and stops nothing (D-20): on all 13 sheets of the sample they are empty.
- A change counts for journals made afterwards. It never leads to a corrected journal by itself, because no figure changed; the same holds for the serial number and model. A keeper can [make the journal again](../../month.md#the-journal-and-its-marks).

| Field | For | On the form |
| --- | --- | --- |
| `contract_number`, `identifier`, `responsible_person`, `phone` | building | rows 1 and 3 |
| `cutoff_1`, `cutoff_2`; `lower_1` to `lower_3`; `upper_1` to `upper_3` | point | row 6: Gо1, Gо2; Gн1 to Gн3; Gв1 to Gв3 |
| `pulse_1` to `pulse_3` | point | row 6: С1 to С3 |
| `cold_water_temperature`, `clock_change`, `scheme`, `power_1`, `power_2`, `report_hour`, `sensor_type`, `heat_control` | point | row 6: tхк, ПЛ, СП, КД1, КД2, ЧР, ТС, AQ |

## Old journals

D-30, C-18. A keeper uploads journals from before the platform to a building: any file up to 20 MB, with a note such as the month. They are stored byte for byte, listed, and never read. The same file twice in a building is stored once. One uploaded by mistake can be hidden, with a reason; it is not deleted while the organisation exists (D-24). An organisation can hold at most 5 GB of them: `journals.old_journals_full`.
