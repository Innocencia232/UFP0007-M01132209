# Test plan

|No.| Test | Data | Input | Expected | Actual | Pass/Fail |

|1| add equipment| normal| cannon printer,P334,2026-11-27,,|equipment added| equipment added| pass|
|2| add equipment without due date| boundary| cannon printer,P334,,,| equipment added| equipment added| pass|
|3| add equipment without ID| invalid| cannon printer| asks again| asks again| pass|
|4| view all equipment| normal| 1| shows a list of all equipment| shows a list of all equipment| pass|
|5| enter input in words on menu| bounadry| "hello"| Invalid input please enter a number|Invalid input please enter a number| pass|
|6| enter input out of range on menu| boundary| 8| INvalid input. Choose a number within range|INvalid input. Choose a number within range|pass|
|7| enter input sighns | invalid| #%| asks again| asks again| pass|
|8| serch for equipment| normal| Dell laptop| Dell laptop,L225,,,|Dell laptop,L225,,,| pass|
|9| search for equipment with small letters| boundary| dell laptop|Dell laptop,L225,,,|Dell laptop,L225,,,| pass|
|10| search for equipment| invalid| delllaptop| asks again | asks again| pass|
|11| search for first equipment on list| normal|Dell laptop| Dell laptop,L225,,,|Dell laptop,L225,,,| pass|
|12| search for last equipment on list| boundary| Cannon projector| cannon projector,P556,,,|cannon projector,P556,,,|pass|


