# Source WHO gov expenditure rout

Each `[n]` block is spreadsheet row n. Text cells are shown as `COL="text"`. Cells in a row that hold the same formula (after adjusting for position) are grouped; a row with more than one pattern is flagged. `[note]` means the cell has a note in `notes/`.

```
[1] A="JRF indicator 6540 - Government Expediture on Routine Immunization including Vaccines (US$)"
[3] A="ISO Code" | B="Country" | C="Region" | D="income"
    E:R  entered values: E=2006, F=2007, G=2008, H=2009, I=2010, J=2011, K=2012, L=2013, M=2014, N=2015, O=2016, P=2017, Q=2018, R=2019
[4] A="AFG" | B="Afghanistan" | C="EMRO" | D="Low"
    E:Q  entered values: E=2000000, F=1930574, G=1930574, H=1884290, I=2518116.107, J=2485900.444, K=1862598.722, L=1239297, M=2050000, N=2500000, O=3584776, P=3282276, Q=4417680  fmt #,##0
[5] A="AGO" | B="Angola" | C="AFRO" | D="Low-Mid"
    E:F,I,Q:R  entered values: E=2100000, F=2100000, I=5450000, Q=28867696.05, R=28689979.83  fmt #,##0
    G:H,J:P  EMPTY (no value, no formula)
[6] A="ALB" | B="Albania" | C="EURO" | D="Up-Mid"
    E:H,O  entered values: E=3600000, F=3960000, G=836370, H=1340674, O=2968135  fmt #,##0
    I:N  EMPTY (no value, no formula)
[7] A="AND" | B="Andorra" | C="EURO" | D="Hi"
    I:Q  entered values: I=609675.8101, J=635265.956, K=571223.0586, L=580921.5428, M=525304.4709, N=445679.9507, O=438861.1111, P=506886.7559, Q=492699.1442  fmt #,##0
[8] A="ARE" | B="United Arab Emirates" | C="EMRO" | D="Hi"
[9] A="ARG" | B="Argentina" | C="AMRO" | D="Up-Mid"
    E:P,R  entered values: E=33673828.96, F=35052802.26, G=26702576.55, H=48446969.46, I=55980481, J=190838603, K=157480887, L=116843954, M=239442180, N=258422915, O=108070268, P=241481251.3, R=247415964.5  fmt #,##0
    Q  EMPTY (no value, no formula)
[10] A="ARM" | B="Armenia" | C="EURO" | D="Up-Mid"
    H:R  entered values: H=450000, I=630000, J=829500, K=1029000, L=2254872.048, M=3480744.096, N=3857145, O=1800000, P=1734663, Q=3779154.351, R=4318845.537  fmt #,##0
[11] A="ATG" | B="Antigua and Barbuda" | C="AMRO" | D="Hi"
    K,P  entered values: K=13006, P=52630  fmt #,##0
[12] A="AUS" | B="Australia" | C="WPRO" | D="Hi"
    I:R  entered values: I=287999895.7, J=349081510.7, K=336956060, L=362193926.8, M=294922938.2, N=313961469.1, O=333000000, P=352038530.9, Q=322546385.5, R=311434106.3  fmt #,##0
[13] A="AUT" | B="Austria" | C="EURO" | D="Hi"
    E  entered values: E=12556504.27  fmt #,##0
[14] A="AZE" | B="Azerbaijan" | C="EURO" | D="Up-Mid"
    F:R  entered values: F=1937426.873, G=3323706.962, H=6229534.71, I=6417093.378, J=6072496.921, K=5727900.465, L=5692410.541, M=4247103.971, N=5682622.101, O=5281419.887, P=3304358.209, Q=3217956.686, R=3504336.471  fmt #,##0
[15] A="BDI" | B="Burundi" | C="AFRO" | D="Low"
    E:R  entered values: E=240896, F=286321.8316, G=287876.4158, H=287876.4158, I=289431, J=324910, K=775136, L=575041, M=796850, N=691363.8326, O=597351.0887, P=1208865.192, Q=1239183.08, R=1329699.22  fmt #,##0
[16] A="BEL" | B="Belgium" | C="EURO" | D="Hi"
[17] A="BEN" | B="Benin" | C="AFRO" | D="Low"
    F:R  entered values: F=869347, G=1046766.747, H=1790405.387, I=2339540, J=1972533.906, K=2044318.933, L=2116103.959, M=2114498.953, N=1717158.188, O=3951101.622, P=2653335.582, Q=1793267.832, R=1106027  fmt #,##0
[18] A="BFA" | B="Burkina Faso" | C="AFRO" | D="Low"
    E:R  entered values: E=4944408.182, F=2642799.479, G=5881327.733, H=4851893.892, I=3822460.051, J=4025805.383, K=3601758.915, L=3177712.446, M=3527387.822, N=3864493.195, O=6406923.097, P=8949353, Q=7263497.596, R=8632594.561  fmt #,##0
[19] A="BGD" | B="Bangladesh" | C="SEARO" | D="Low-Mid"
    E:R  entered values: E=17713235, F=19205753.62, G=28960000, H=24200000, I=25122778, J=23745000, K=19624614, L=16559890, M=23907485, N=30720038, O=33735195, P=24185517, Q=31583031, R=39016960  fmt #,##0
[20] A="BGR" | B="Bulgaria" | C="EURO" | D="Up-Mid"
    I:P  entered values: I=18465222.5, J=31082438.3, K=24359689.23, L=14590446.18, M=21258657.17, N=16103674.9, O=26111592.94, P=26593818.54  fmt #,##0
[21] A="BHR" | B="Bahrain" | C="EMRO" | D="Hi"
    O:R  entered values: O=5974007.979, P=7827816.489, Q=7847310.239, R=8390965.426  fmt #,##0
[22] A="BHS" | B="Bahamas" | C="AMRO" | D="Hi"
    E:P  entered values: E=1087081.82, F=1087081.82, G=683400, H=850000, I=725000, J=600000, K=751129, L=715849, M=938603, N=983525, O=1091530.5, P=1199536  fmt #,##0
[23] A="BIH" | B="Bosnia and Herzegovina" | C="EURO" | D="Up-Mid"
    O  entered values: O=2546074.039  fmt #,##0
[24] A="BLR" | B="Belarus" | C="EURO" | D="Up-Mid"
    E:P  entered values: E=4933815, F=5203672.07, G=8369455.497, H=11152905.21, I=7241560, J=7776989, K=11586027, L=8389860, M=5730540, N=4677920, O=7816499, P=7889462  fmt #,##0
[25] A="BLZ" | B="Belize" | C="AMRO" | D="Up-Mid"
    E:Q  entered values: E=235192.34, F=466804, G=381863.89, H=319891.19, I=417820.595, J=515750, K=293535, L=326113, M=385735, N=456616, O=668378, P=596787, Q=223966.86  fmt #,##0
[26] A="BOL" | B="Bolivia" | C="AMRO" | D="Low-Mid"
    E:P,R  entered values: E=8133625, F=6234709, G=8320833, H=11836314.75, I=12212570.88, J=12588827, K=11543982, L=10159888.86, M=15107807.24, N=15951514, O=13228538, P=23376555.14, R=13522702.03  fmt #,##0
    Q  EMPTY (no value, no formula)
[27] A="BRA" | B="Brazil" | C="AMRO" | D="Up-Mid"
    F:P,R  entered values: F=483200000, G=483182394, H=404492243.7, I=665518781.3, J=554595724, K=566980923.2, L=579366122.5, M=847603360.6, N=682303159.8, O=854962672.9, P=1194216355, R=1412893531  fmt #,##0
    Q  EMPTY (no value, no formula)
[28] A="BRB" | B="Barbados" | C="AMRO" | D="Hi"
    F:G,I:Q  entered values: F=510000, G=600000, I=502000, J=1000000, K=332489, L=363244.5, M=394000, N=1948847, O=680250, P=648750, Q=513786  fmt #,##0
    H  EMPTY (no value, no formula)
[29] A="BRN" | B="Brunei Darussalam" | C="WPRO" | D="Hi"
    R  entered values: R=1557668.349  fmt #,##0
[30] A="BTN" | B="Bhutan" | C="SEARO" | D="Low-Mid"
    E:J,M:R  entered values: E=640077.6922, F=1230032.528, G=1128781, H=377024.8299, I=274592.915, J=172161, M=91500, N=90400, O=87570, P=40000, Q=177290, R=590805  fmt #,##0
    K:L  EMPTY (no value, no formula)
[31] A="BWA" | B="Botswana" | C="AFRO" | D="Up-Mid"
    E:P  entered values: E=343807, F=343806.6072, G=521304.43, H=698802.2529, I=836077.9407, J=1731257.329, K=5817814.353, L=9904371.378, M=3520754, N=9521875, O=6851170, P=5544653  fmt #,##0
[32] A="CAF" | B="Central African Republic" | C="AFRO" | D="Low"
    E:Q  entered values: E=57373.25722, F=66768.66972, G=52217.14486, H=37665.62, I=80762.94052, J=166453, K=65477, L=137496.8828, M=155065.4127, N=69865, O=124244, P=168358.7314, Q=428446.2817  fmt #,##0
[33] A="CAN" | B="Canada" | C="AMRO" | D="Hi"
[34] A="CHE" | B="Switzerland" | C="EURO" | D="Hi"
[35] A="CHL" | B="Chile" | C="AMRO" | D="Hi"
    E:Q  entered values: E=27703103, F=40000000, G=45065666.94, H=47598500.4, I=50131333.87, J=57005159.94, K=63878986, L=30843797, M=41480018, N=48052713, O=44580605, P=48742987, Q=53972076.18  fmt #,##0
[36] A="CHN" | B="China" | C="WPRO" | D="Up-Mid"
    G:P  entered values: G=391615818.6, H=271673449.1, I=299811676.1, J=313848693.5, K=321269489, L=311343123.7, M=313999521.8, N=362918952.7, O=468217661.1, P=547058339.3  fmt #,##0
[37] A="CIV" | B="Côte d'Ivoire" | C="AFRO" | D="Low-Mid"
    E:R  entered values: E=4274174.882, F=5167218.096, G=5530223.511, H=4075899.256, I=5501268.647, J=3727561, K=10413080, L=9087070, M=7660098, N=6233126, O=10130040.93, P=10022706.25, Q=11943787.13, R=21935001.97  fmt #,##0
[38] A="CMR" | B="Cameroon" | C="AFRO" | D="Low-Mid"
    E:R  entered values: E=3910296.046, F=10716876, G=13220441, H=2704371.792, I=5385915.729, J=6307563.16, K=2850283.076, L=4415101.895, M=4947260.904, N=4723748.127, O=4542973.507, P=5473013.92, Q=4594610.179, R=9806466.2  fmt #,##0
[39] A="COD" | B="Democratic Republic of the Congo" | C="AFRO" | D="Low"
    E,H:R  entered values: E=3206520, H=1870993, I=1849496.5, J=1828000, K=4469057, L=4999802, M=3845799, N=3158375, O=3934332, P=633902, Q=4981887, R=7284000  fmt #,##0
    F:G  EMPTY (no value, no formula)
[40] A="COG" | B="Congo (The)" | C="AFRO" | D="Low-Mid"
    F:Q  entered values: F=698139.5682, G=513613.5505, H=487096.393, I=492653.9262, J=768239, K=1516930.479, L=1705019.422, M=2556926.206, N=1898326.875, O=1161872.375, P=453534.5674, Q=1730542.391  fmt #,##0
[41] A="COK" | B="Cook Islands" | C="WPRO" | D="Up-Mid"
    E:I,Q:R  entered values: E=7731.761883, F=20100, G=3514.444366, H=7169, I=64869.54015, Q=7957.054969, R=7576.381454  fmt #,##0
    J:P  EMPTY (no value, no formula)
[42] A="COL" | B="Colombia" | C="AMRO" | D="Up-Mid"
    E:P,R  entered values: E=40874428, F=40874428, G=31477480, H=48650864.92, I=58818257, J=100229518, K=92691277, L=114084578, M=99857080, N=74333038, O=47854084.14, P=93276899.58, R=118024727.6  fmt #,##0
    Q  EMPTY (no value, no formula)
[43] A="COM" | B="Comoros" | C="AFRO" | D="Low-Mid"
    E:R  entered values: E=95000, F=363047, G=330000, H=360000, I=400000, J=310317, K=220634, L=107195.0506, M=52632, N=200000, O=72289, P=90820, Q=73757, R=99344  fmt #,##0
[44] A="CPV" | B="Cabo Verde" | C="AFRO" | D="Low-Mid"
[45] A="CRI" | B="Costa Rica" | C="AMRO" | D="Up-Mid"
    G,I:Q  entered values: G=10206587.25, I=34819273, J=6004595.16, K=10974990, L=12184328.96, M=13824393, N=14820006, O=15815619, P=16982563.82, Q=21485000  fmt #,##0
    H  EMPTY (no value, no formula)
[46] A="CUB" | B="Cuba" | C="AMRO" | D="Up-Mid"
    E:R  entered values: E=13547251.32, F=14001933.25, G=14456615.19, H=15035208.99, I=22308197.42, J=21197303.24, K=18538221, L=15261695, M=26102700, N=26102700, O=26098200, P=26102000, Q=38793650, R=38795150  fmt #,##0
[47] A="CYP" | B="Cyprus" | C="EURO" | D="Hi"
[48] A="CZE" | B="Czech Republic" | C="EURO" | D="Hi"
[49] A="DEU" | B="Germany" | C="EURO" | D="Hi"
[50] A="DJI" | B="Djibouti" | C="EMRO" | D="Low-Mid"
    E:P,R  entered values: E=309392, F=309392, G=352600, H=335000, I=805165, J=694910, K=1426598, L=1624519, M=1725735, N=1802329, O=1891234, P=1973983.5, R=1711000  fmt #,##0
    Q  EMPTY (no value, no formula)
[51] A="DMA" | B="Dominica" | C="AMRO" | D="Up-Mid"
    H:Q  entered values: H=15528.91, I=16047.84, J=54243, K=59558, L=52501, M=45444, N=64703, O=25641, P=1318877, Q=530942.92  fmt #,##0
[52] A="DNK" | B="Denmark" | C="EURO" | D="Hi"
    I:P  entered values: I=58695330, J=60591328, K=36105839, L=34968041, M=28807760, N=21258953, O=17574658, P=22547123.67  fmt #,##0
[53] A="DOM" | B="Dominican Republic" | C="AMRO" | D="Up-Mid"
    E:P,R  entered values: E=8928414.04, F=3039368.88, G=4187270.42, H=3138365.21, I=3093353, J=4283654, K=5981476, L=17997762, M=8075918, N=8075918, O=11421284.05, P=13690978.22, R=17714557.68  fmt #,##0
    Q  EMPTY (no value, no formula)
[54] A="DZA" | B="Algeria" | C="AFRO" | D="Up-Mid"
    H,M:Q  entered values: H=12996931, M=41680179.89, N=38984643.34, O=91371695, P=126156794, Q=120075004  fmt #,##0
    I:L  EMPTY (no value, no formula)
[55] A="ECU" | B="Ecuador" | C="AMRO" | D="Up-Mid"
    E:Q  entered values: E=7213286.18, F=12476386.59, G=22712300, H=33340294.68, I=50117582, J=52992554, K=48127535, L=31679053, M=43188544, N=54698035, O=61658567, P=38626052, Q=39321391.8  fmt #,##0
[56] A="EGY" | B="Egypt" | C="EMRO" | D="Low-Mid"
    E:F,I:P  entered values: E=52394425.23, F=53246246.14, I=56872034.55, J=55594555.98, K=49498147, L=65510127, M=63559322.03, N=58340538.39, O=44687189.67, P=35990372.21  fmt #,##0
    G:H  EMPTY (no value, no formula)
[57] A="ERI" | B="Eritrea" | C="AFRO" | D="Low"
    J:R  entered values: J=435894, K=448971, L=462440, M=462440, N=476312, O=691641, P=429868.2927, Q=507595.0249, R=570995.0249  fmt #,##0
[58] A="ESP" | B="Spain" | C="EURO" | D="Hi"
[59] A="EST" | B="Estonia" | C="EURO" | D="Hi"
    E:R  entered values: E=24108488.2, F=26041666.67, G=36029411.76, H=33440156.05, I=3333510, J=3000074, K=3011715, L=3367663, M=1675099, N=2400000, O=2102535.104, P=2839280.282, Q=5040580.379, R=3972117.498  fmt #,##0
[60] A="ETH" | B="Ethiopia" | C="AFRO" | D="Low"
    H:R  entered values: H=16000000, I=41922283.51, J=23726176.25, K=5530069, L=29390930.81, M=36333665.4, N=43276400, O=49721033.49, P=51212664.5, Q=53875222.53, R=32759096.34  fmt #,##0
[61] A="FIN" | B="Finland" | C="EURO" | D="Hi"
    E:P  entered values: E=13812154.7, F=14700195, G=15588235.29, H=14769402.26, I=22555572.95, J=26985275.7, K=24927845.52, L=23574474.75, M=22883491.84, N=22192508.92, O=27000000, P=31552942.72  fmt #,##0
[62] A="FJI" | B="Fiji" | C="WPRO" | D="Up-Mid"
    N  entered values: N=3182171.829  fmt #,##0
[63] A="FRA" | B="France" | C="EURO" | D="Hi"
[64] A="FSM" | B="Micronesia" | C="WPRO" | D="Low-Mid"
    E:I  entered values: E=8000, F=10000, G=10000, H=10000, I=10000  fmt #,##0
[65] A="GAB" | B="Gabon" | C="AFRO" | D="Up-Mid"
    E:R  entered values: E=1156071.133, F=3768867, G=818958.1461, H=4824035.475, I=3162229.661, J=1500423.847, K=1619893.15, L=1673953.526, M=1322000, N=447000, O=421578.051, P=307795.9001, Q=451668.0701, R=904574.2239  fmt #,##0
[66] A="GBR" | B="United Kingdom" | C="EURO" | D="Hi"
    E:F  entered values: E=184297825.3, F=300240192.2  fmt #,##0
[67] A="GEO" | B="Georgia" | C="EURO" | D="Up-Mid"
    E:R  entered values: E=712000, F=918000, G=1015758, H=1144580, I=2840587, J=932216, K=1066354, L=2319163, M=3465081, N=3243311, O=5524119.573, P=7164667.253, Q=8558322.595, R=8003846.502  fmt #,##0
[68] A="GHA" | B="Ghana" | C="AFRO" | D="Low-Mid"
    G,K:R  entered values: G=4540983.72, K=5055561, L=5234535, M=5335036, N=7954624, O=8944000, P=13234543, Q=6000000, R=14895212.57  fmt #,##0
    H:J  EMPTY (no value, no formula)
[69] A="GIN" | B="Guinea" | C="AFRO" | D="Low"
    E:P,R  entered values: E=848116, F=657444, G=584167, H=456524, I=328881, J=1773455, K=1311900, L=1616768, M=3040693, N=1076692, O=497671, P=1506409, R=4776830  fmt #,##0
    Q  EMPTY (no value, no formula)
[70] A="GMB" | B="Gambia" | C="AFRO" | D="Low"
    E:F,K:Q  entered values: E=285045.193, F=723663.6679, K=705000, L=762500, M=820000, N=853200, O=883400, P=886600, Q=569792  fmt #,##0
    G:J  EMPTY (no value, no formula)
[71] A="GNB" | B="Guinea-Bissau" | C="AFRO" | D="Low"
    J,N:R  entered values: J=131173.5073, N=107500, O=73500, P=212000, Q=146752.19, R=202500  fmt #,##0
    K:M  EMPTY (no value, no formula)
[72] A="GNQ" | B="Equatorial Guinea" | C="AFRO" | D="Up-Mid"
    F:R  entered values: F=166921.6743, G=218400, H=167000, I=37148, J=62471.19, K=116039.095, L=169607, M=195019, N=222635, O=590805, P=590805, Q=367766.36, R=592573.85  fmt #,##0
[73] A="GRC" | B="Greece" | C="EURO" | D="Hi"
[74] A="GRD" | B="Grenada" | C="AMRO" | D="Up-Mid"
    E:Q  entered values: E=40608.1, F=65907, G=60907, H=95038.43, I=108337, J=78041, K=115944, L=75146, M=96912, N=116808, O=117292, P=183912, Q=287844.5  fmt #,##0
[75] A="GTM" | B="Guatemala" | C="AMRO" | D="Up-Mid"
    E:P  entered values: E=7132422, F=9002848.9, G=6204981.574, H=6435567.84, I=12951873, J=13318485.45, K=30147938.56, L=22350347, M=26361628, N=39908496.74, O=31156008.88, P=26410739.61  fmt #,##0
[76] A="GUY" | B="Guyana" | C="AMRO" | D="Up-Mid"
    E:P,R  entered values: E=1376680, F=504576, G=476000, H=1472230, I=1173124, J=874018, K=1545402, L=1920720, M=1890980, N=1890980, O=3101272, P=2438931, R=897199  fmt #,##0
    Q  EMPTY (no value, no formula)
[77] A="HND" | B="Honduras" | C="AMRO" | D="Low-Mid"
    E:R  entered values: E=7528200, F=13987230, G=22275000, H=11248500, I=10200787, J=12195240, K=8357269, L=9498744, M=10554124, N=13753394, O=11086925, P=13961333, Q=18280058, R=16711310.94  fmt #,##0
[78] A="HRV" | B="Croatia" | C="EURO" | D="Hi"
    O  entered values: O=9630565.135  fmt #,##0
[79] A="HTI" | B="Haiti" | C="AMRO" | D="Low"
    E:F,P:Q  entered values: E=69662.12, F=200000, P=184912, Q=1468416.27  fmt #,##0
    G:O  EMPTY (no value, no formula)
[80] A="HUN" | B="Hungary" | C="EURO" | D="Hi"
    J:Q  entered values: J=27357059.36, K=22211935.63, L=22351863.03, M=13489394.26, N=25162025.34, O=22518658.44, P=25880719.95, Q=35771956.55  fmt #,##0
[81] A="IDN" | B="Indonesia" | C="SEARO" | D="Low-Mid"
    E:P,R  entered values: E=36411013.06, F=33737950.96, G=31064888.86, H=43877546.1, I=55094089.38, J=66310632.66, K=65798655.23, L=65286677.8, M=47458493.6, N=56352112.06, O=78564541.23, P=86228082.18, R=91886179  fmt #,##0
    Q  EMPTY (no value, no formula)
[82] A="IND" | B="India" | C="SEARO" | D="Low-Mid"
    E:P,R  entered values: E=69000000, F=64250000, G=57004679.9, H=72313362.38, I=98413590.42, J=107134075.2, K=149709703.5, L=93604129.65, M=100554621.8, N=93686966.53, O=143129041.1, P=186669336.3, R=288568613.1  fmt #,##0
    Q  EMPTY (no value, no formula)
[83] A="IRL" | B="Ireland" | C="EURO" | D="Hi"
    E:Q  entered values: E=75339025.62, F=95022453.98, G=114705882.4, H=110424455, I=106143027.7, J=111336877.6, K=108793945.1, L=106251012.7, M=114280550.8, N=88770035.67, O=96221995.17, P=103673954.7, Q=109775137.1  fmt #,##0
[84] A="IRN" | B="Iran" | C="EMRO" | D="Up-Mid"
    I:P  entered values: I=17000000, J=17000000, K=25000000, L=25000000, M=40000000, N=35000000, O=47500000, P=46000000  fmt #,##0
[85] A="IRQ" | B="Iraq" | C="EMRO" | D="Up-Mid"
    E:H,L:O  entered values: E=30000000, F=30000000, G=32000000, H=30000000, L=55000000, M=60000000, N=231000000, O=201712500  fmt #,##0
    I:K  EMPTY (no value, no formula)
[86] A="ISL" | B="Iceland" | C="EURO" | D="Hi"
    E:Q  entered values: E=2137361.072, F=1215509.968, G=1103052.913, H=990595.8586, I=1227609, J=1743314.046, K=1968328.766, L=1696786.735, M=1425244.704, N=1071438.564, O=1157586.396, P=1084772.202, Q=1594088.094  fmt #,##0
[87] A="ISR" | B="Israel" | C="EURO" | D="Hi"
[88] A="ITA" | B="Italy" | C="EURO" | D="Hi"
[89] A="JAM" | B="Jamaica" | C="AMRO" | D="Up-Mid"
    E:Q  entered values: E=7778897, F=6836189.296, G=7201094.148, H=7565999, I=9057376, J=3433665, K=3483142, L=3418468, M=1617847, N=1765160, O=2292581, P=2166985, Q=2074258.86  fmt #,##0
[90] A="JOR" | B="Jordan" | C="EMRO" | D="Up-Mid"
    E:R  entered values: E=8500000, F=10000000, G=11000000, H=15000000, I=14084507.04, J=14084507.04, K=16901408.45, L=19718309.86, M=19718309.86, N=28169014.08, O=32394366.2, P=34872363.38, Q=30000000, R=29577464.79  fmt #,##0
[91] A="JPN" | B="Japan" | C="WPRO" | D="Hi"
[92] A="KAZ" | B="Kazakhstan" | C="EURO" | D="Up-Mid"
    F:G,I:R  entered values: F=8486041.278, G=24081871.7, I=22645991, J=43034457.46, K=58871242.51, L=74708027.55, M=68912784.32, N=71731996.47, O=71112253.29, P=94001666.75, Q=76730825.08, R=74698962.49  fmt #,##0
    H  EMPTY (no value, no formula)
[93] A="KEN" | B="Kenya" | C="AFRO" | D="Low-Mid"
    E:O,Q:R  entered values: E=5575519.862, F=10361436.43, G=7063500, H=6663454, I=6263408, J=6463301, K=6101297, L=5739293, M=5311200, N=4293739.042, O=8094991.39, Q=7430000, R=7530000  fmt #,##0
    P  EMPTY (no value, no formula)
[94] A="KGZ" | B="Kyrgyzstan" | C="EURO" | D="Low-Mid"
    E,H:P,R  entered values: E=500000, H=1454436, I=1104299.326, J=754162.6528, K=757374.6968, L=815474.7461, M=857344.2851, N=1557338, O=992419, P=1425068.705, R=1054193.794  fmt #,##0
    F:G,Q  EMPTY (no value, no formula)
[95] A="KHM" | B="Cambodia" | C="WPRO" | D="Low-Mid"
    E:R  entered values: E=1390700, F=1584800, G=2231044, H=1161164, I=2778140, J=3055957.6, K=2665531.3, L=2275105, M=2341265.5, N=2407426, O=2676568, P=3081621, Q=3372316, R=3102385  fmt #,##0
[96] A="KIR" | B="Kiribati" | C="WPRO" | D="Low-Mid"
    J,P:Q  entered values: J=41314.67425, P=141204, Q=141204  fmt #,##0
    K:O  EMPTY (no value, no formula)
[97] A="KNA" | B="Saint Kitts and Nevis" | C="AMRO" | D="Hi"
    G:P  entered values: G=20082.82, H=18882.82, I=27392, J=21790, K=23662, L=28874.88, M=24675.12, N=6932, O=34192.69977, P=30382  fmt #,##0
[98] A="KOR" | B="Republic of Korea" | C="WPRO" | D="Hi"
    H:R  entered values: H=34000000, I=34000000, J=65000000, K=135000000, L=205000000, M=389000000, N=490781122, O=243000000, P=629800000, Q=734300000, R=580111785  fmt #,##0
[99] A="KWT" | B="Kuwait" | C="EMRO" | D="Hi"
[100] A="LAO" | B="Lao People's Democratic Republic (the)" | C="WPRO" | D="Low-Mid"
    E:P,R  entered values: E=433867, F=295000, G=350000, H=269388, I=320000, J=285000, K=250000, L=250000, M=4473785, N=6747667, O=5126412.931, P=3505158.861, R=3793103.448  fmt #,##0
    Q  EMPTY (no value, no formula)
[101] A="LBN" | B="Lebanon" | C="EMRO" | D="Up-Mid"
    E:R  entered values: E=995024.8756, F=1326699.834, G=1824212.272, H=2255389.718, I=2786069.652, J=2520729.685, K=3316749.585, L=4311774.461, M=5041459.37, N=7396351.575, O=8000000, P=12000000, Q=12000000, R=12000000  fmt #,##0
[102] A="LBR" | B="Liberia" | C="AFRO" | D="Low"
[103] A="LBY" | B="Libya" | C="EMRO" | D="Up-Mid"
    G:H  entered values: G=19614253.02, H=19146390.11  fmt #,##0
[104] A="LCA" | B="Saint Lucia" | C="AMRO" | D="Up-Mid"
    F:Q  entered values: F=126950, G=195600, H=188400, I=77463.63, J=55615.54444, K=83847.44222, L=112079.34, M=75088.14, N=263222, O=143938, P=129870, Q=155695.33  fmt #,##0
[105] A="LKA" | B="Sri Lanka" | C="SEARO" | D="Up-Mid"
    E:O  entered values: E=9040711, F=9764756, G=6882378, H=4000000, I=12384000, J=12625562, K=8814640, L=13913997, M=6139013, N=4791064, O=8281358  fmt #,##0
[106] A="LSO" | B="Lesotho" | C="AFRO" | D="Low-Mid"
    J:P,R  entered values: J=513753, K=358877.6998, L=204002.3996, M=1151086.97, N=86849, O=784917, P=518840.812, R=380846.0657  fmt #,##0
    Q  EMPTY (no value, no formula)
[107] A="LTU" | B="Lithuania" | C="EURO" | D="Hi"
[108] A="LUX" | B="Luxembourg" | C="EURO" | D="Hi"
[109] A="LVA" | B="Latvia" | C="EURO" | D="Hi"
    L:P,R  entered values: L=6628186.04, M=10773249.08, N=9303940.835, O=9939692.587, P=9869948.674, R=12234383.95  fmt #,##0
    Q  EMPTY (no value, no formula)
[110] A="MAR" | B="Morocco" | C="EMRO" | D="Low-Mid"
    E:H  entered values: E=5102200, F=9608465.806, G=14114731.61, H=14114731.61  fmt #,##0
[111] A="MCO" | B="Monaco" | C="EURO" | D="Hi"
[112] A="MDA" | B="Republic of Moldova" | C="EURO" | D="Low-Mid"
    H:I,L:R  entered values: H=1200463, I=703875.41, L=2174037, M=1945995, N=1240231.85, O=960404.3559, P=1200433.706, Q=1016521.718, R=1389570.163  fmt #,##0
    J:K  EMPTY (no value, no formula)
[113] A="MDG" | B="Madagascar" | C="AFRO" | D="Low"
    E:P,R  entered values: E=677525, F=1190459, G=1340822, H=2912052, I=413955, J=911352, K=1329336.837, L=2126347, M=2732758, N=3339169, O=1250038, P=2467250, R=2438817  fmt #,##0
    Q  EMPTY (no value, no formula)
[114] A="MDV" | B="Maldives" | C="SEARO" | D="Up-Mid"
    E:F,I:P  entered values: E=263281.25, F=178125, I=160075, J=146579, K=149226, L=234668, M=237457, N=226754, O=250000, P=196475  fmt #,##0
    G:H  EMPTY (no value, no formula)
[115] A="MEX" | B="Mexico" | C="AMRO" | D="Up-Mid"
    E:J,M:P  entered values: E=47664097.6, F=71362963.87, G=210557349.9, H=188589518.9, I=485693299.9, J=101003741.1, M=346061159, N=200460680.2, O=372742872.6, P=288062451.7  fmt #,##0
    K:L  EMPTY (no value, no formula)
[116] A="MHL" | B="Marshall Islands" | C="WPRO" | D="Up-Mid"
    E:F,H:R  entered values: E=10000, F=10000, H=17000, I=200000, J=30000, K=30000, L=30000, M=30000, N=30000, O=30000, P=30000, Q=30000, R=30000  fmt #,##0
    G  EMPTY (no value, no formula)
[117] A="MKD" | B="The former Yugoslav Republic of Macedonia" | C="EURO" | D="Up-Mid"
    F:H,K:L,O  entered values: F=1375000, G=2200000, H=3854822.837, K=4093693.393, L=5935940.724, O=4342230.57  fmt #,##0
    I:J,M:N  EMPTY (no value, no formula)
[118] A="MLI" | B="Mali" | C="AFRO" | D="Low"
    E:F,H:R  entered values: E=1327617.172, F=1860571.577, H=6122820, I=6723647.61, J=4458359.805, K=2193072, L=3837631.5, M=5482191, N=10381263.33, O=16984040, P=7405244, Q=16666457.38, R=17250411  fmt #,##0
    G  EMPTY (no value, no formula)
[119] A="MLT" | B="Malta" | C="EURO" | D="Hi"
[120] A="MMR" | B="Myanmar" | C="SEARO" | D="Low-Mid"
    I:O,Q:R  entered values: I=506980, J=1243780, K=2633822, L=3137072, M=2820015, N=12464922, O=11642434.5, Q=21000000, R=15619285  fmt #,##0
    P  EMPTY (no value, no formula)
[121] A="MNE" | B="Montenegro" | C="EURO" | D="Up-Mid"
[122] A="MNG" | B="Mongolia" | C="WPRO" | D="Low-Mid"
    J:Q  entered values: J=1509542.566, K=1331699.287, L=2521154.815, M=2360074.362, N=2772224.959, O=2173697.979, P=1957682.155, Q=2574286.304  fmt #,##0
[123] A="MOZ" | B="Mozambique" | C="AFRO" | D="Low"
    F:R  entered values: F=2183922, G=3742082, H=4458792, I=3678367, J=4205882, K=4771068, L=6130857, M=5429220, N=4727583, O=5851418, P=6062517, Q=9930470.588, R=2720151.067  fmt #,##0
[124] A="MRT" | B="Mauritania" | C="AFRO" | D="Low-Mid"
    F:R  entered values: F=591677.7622, G=676986.1191, H=762294.4759, I=815980, J=493770, K=453023.3, L=412276.6, M=3556218, N=836146, O=1089278, P=1857831, Q=1486316.67, R=2167790  fmt #,##0
[125] A="MUS" | B="Mauritius" | C="AFRO" | D="Up-Mid"
    J:O  entered values: J=1428273, K=708818.6356, L=377833, M=947043.9167, N=1323570.102, O=3404615  fmt #,##0
[126] A="MWI" | B="Malawi" | C="AFRO" | D="Low"
    F,H:J,L:R  entered values: F=4642360, H=3541911.796, I=3409312.302, J=3277989, L=1345500, M=1651330, N=1247665, O=844000, P=1250392, Q=1415004.23, R=3413983.274  fmt #,##0
    G,K  EMPTY (no value, no formula)
[127] A="MYS" | B="Malaysia" | C="WPRO" | D="Up-Mid"
    F:J,N:O  entered values: F=13381818.18, G=13800138, H=15888327.75, I=39738125.75, J=41830024.35, N=19224171.04, O=33672214.79  fmt #,##0
    K:M  EMPTY (no value, no formula)
[128] A="NAM" | B="Namibia" | C="AFRO" | D="Up-Mid"
    F,I:K,O:R  entered values: F=1703238.993, I=1798060.106, J=2394588.744, K=2991117.383, O=7916604.122, P=4899636.218, Q=4158869.494, R=3696250.457  fmt #,##0
    G:H,L:N  EMPTY (no value, no formula)
[129] A="NER" | B="Niger" | C="AFRO" | D="Low"
    I,N:R  entered values: I=1345617.884, N=4513145.659, O=4188795.576, P=4236768.679, Q=5899067.719, R=7337050.085  fmt #,##0
    J:M  EMPTY (no value, no formula)
[130] A="NGA" | B="Nigeria" | C="AFRO" | D="Low-Mid"
    E,I,M:Q  entered values: E=93275243.58, I=24218548, M=49205698, N=120829723, O=185000000, P=78145947, Q=26465218.94  fmt #,##0
    F:H,J:L  EMPTY (no value, no formula)
[131] A="NIC" | B="Nicaragua" | C="AMRO" | D="Low-Mid"
    E:R  entered values: E=7086838, F=6916557, G=9248215, H=9018113.58, I=10864144, J=8132275, K=8294421, L=10487590, M=11044478, N=11660708, O=10428851, P=13582399, Q=11150735.22, R=15745981.27  fmt #,##0
[132] A="NIU" | B="Niue" | C="WPRO" | D="Up-Mid"
    E,I,N,R  entered values: E=5000, I=5054, N=7500, R=6588.157786  fmt #,##0
    F:H,J:M,O:Q  EMPTY (no value, no formula)
[133] A="NLD" | B="The Netherlands" | C="EURO" | D="Hi"
    E,G:O,Q:R  entered values: E=70316423.91, G=205882352.9, H=122613905.5, I=116758260, J=115512010.5, K=114161561.8, L=117938780.7, M=106307347.8, N=106524042.8, O=105366191, Q=108004570.3, R=117670261.1  fmt #,##0
    F,P  EMPTY (no value, no formula)
[134] A="NOR" | B="Norway" | C="EURO" | D="Hi"
    F:H  entered values: F=27484252.04, G=29045055.26, H=38402238.01  fmt #,##0
[135] A="NPL" | B="Nepal" | C="SEARO" | D="Low"
    E:R  entered values: E=8319296.535, F=1999247.158, G=4434510.627, H=2021079.391, I=4975623.281, J=2887911.375, K=3742330.131, L=4596748.887, M=2068013.437, N=7127594.839, O=8541473.379, P=5942539.44, Q=5902260.245, R=5329879.734  fmt #,##0
[136] A="NRU" | B="Nauru" | C="WPRO" | D="Up-Mid"
    F:H,J,Q:R  entered values: F=4183.750314, G=4193.927193, H=19497.73826, J=12577.95, Q=6124, R=5371  fmt #,##0
    I,K:P  EMPTY (no value, no formula)
[137] A="NZL" | B="New Zealand" | C="WPRO" | D="Hi"
    I:P  entered values: I=55846830.07, J=54493428.33, K=56305184.04, L=67456326.74, M=78202168.14, N=80005342.78, O=87229938.89, P=114248128.6  fmt #,##0
[138] A="OMN" | B="Oman" | C="EMRO" | D="Hi"
    E:J  entered values: E=15584416, F=15584416, G=15584416, H=8578559.168, I=9904775.033, J=9904775.033  fmt #,##0
[139] A="PAK" | B="Pakistan" | C="EMRO" | D="Low-Mid"
    E:R  entered values: E=33554610.57, F=78711000, G=71836708.9, H=67256455.22, I=42082588.96, J=52909491.48, K=63736394, L=31169569, M=34648997.77, N=22256156.55, O=40600289.12, P=33299947.28, Q=97402703.78, R=45789387.59  fmt #,##0
[140] A="PAN" | B="Panama" | C="AMRO" | D="Hi"
    E:P  entered values: E=8675605.5, F=11234829.15, G=13794052.81, H=15000000, I=18475976, J=26623319, K=23849045, L=23996790, M=25680823, N=31571276, O=50078817, P=38574264.95  fmt #,##0
[141] A="PER" | B="Peru" | C="AMRO" | D="Up-Mid"
    E:Q  entered values: E=35479350.99, F=32090328.54, G=29016654.04, H=125450949.4, I=135165450.7, J=90008648.28, K=122224240.5, L=59908061, M=70899254.95, N=136431304.4, O=88054336.11, P=157857413.2, Q=235932546.5  fmt #,##0
[142] A="PHL" | B="Philippines" | C="WPRO" | D="Low-Mid"
    E:I,L:Q  entered values: E=6270000, F=9621135.294, G=10897203.05, H=32050419, I=53203674, L=46469689, M=56312394, N=65929960.89, O=82118272.42, P=77375241.67, Q=140520301.2  fmt #,##0
    J:K  EMPTY (no value, no formula)
[143] A="PLW" | B="Palau" | C="WPRO" | D="Hi"
    E  entered values: E=81000  fmt #,##0
[144] A="PNG" | B="Papua New Guinea" | C="WPRO" | D="Low-Mid"
    E:P  entered values: E=3038751, F=2750000, G=2750000, H=6435002, I=1103229.152, J=1687073.223, K=3157827.025, L=2118612.729, M=3292233.625, N=452725.2105, O=1049973.643, P=321455.6193  fmt #,##0
[145] A="POL" | B="Poland" | C="EURO" | D="Hi"
[146] A="PRK" | B="Democratic Peoples Republic of Korea" | C="SEARO" | D="Low"
    F:R  entered values: F=3769162, G=3769162, H=3500000, I=1407778.266, J=4836338, K=8850566, L=8524198, M=8524198, N=8361014, O=8279422, P=2615000, Q=2615000, R=2860000  fmt #,##0
[147] A="PRT" | B="Portugal" | C="EURO" | D="Hi"
[148] A="PRY" | B="Paraguay" | C="AMRO" | D="Up-Mid"
    E:R  entered values: E=9043750.96, F=10379055.01, G=9245595.815, H=8112136.62, I=8112137, J=18675228, K=34007777, L=24891934.5, M=15776092, N=14527025, O=24419575, P=30585823, Q=23524706.6, R=15569231  fmt #,##0
[149] A="PSE" | B="West Bank and Gaza" | C="EMRO"
    R  entered values: R=8940004  fmt #,##0
[150] A="QAT" | B="Qatar" | C="EMRO" | D="Hi"
    F,K:L,O:P  entered values: F=19230769.23, K=8552406.099, L=6593406.593, O=686813.1868, P=12687119.23  fmt #,##0
    G:J,M:N  EMPTY (no value, no formula)
[151] A="ROU" | B="Romania" | C="EURO" | D="Up-Mid"
    G:H  entered values: G=9130969.868, H=13445708.85  fmt #,##0
[152] A="RUS" | B="Russia" | C="EURO" | D="Up-Mid"
    P,R  entered values: P=222855257.8, R=355936433.5  fmt #,##0
[153] A="RWA" | B="Rwanda" | C="AFRO" | D="Low"
    E:R  entered values: E=1584772, F=1558657, G=2540000, H=2270422.85, I=2144811.796, J=2327803.898, K=2510796, L=2564133.078, M=2463874, N=5065955, O=1618699, P=1797713, Q=1648091, R=1739298  fmt #,##0
[154] A="SAU" | B="Saudi Arabia" | C="EMRO" | D="Hi"
    P:R  entered values: P=213333333.3, Q=213333333.3, R=306666666.7  fmt #,##0
[155] A="SDN" | B="Sudan" | C="EMRO" | D="Low-Mid"
    E:R  entered values: E=7431238, F=7278017, G=1046789.781, H=2155323.919, I=4050984.822, J=3527879, K=8146670, L=7057472, M=6124720, N=5227029, O=5176685, P=6322682, Q=6437292, R=7881047  fmt #,##0
[156] A="SEN" | B="Senegal" | C="AFRO" | D="Low-Mid"
    F:G,I:R  entered values: F=4924484.849, G=1700000, I=1817166.162, J=2828363.116, K=7980174, L=2893668, M=2216761.223, N=1954000, O=3158582.613, P=10176155.4, Q=4442880.9, R=15379396  fmt #,##0
    H  EMPTY (no value, no formula)
[157] A="SGP" | B="Singapore" | C="WPRO" | D="Hi"
[158] A="SLB" | B="Solomon Islands" | C="WPRO" | D="Low-Mid"
    E:G,I:P  entered values: E=114285, F=114285, G=168285.75, I=1022646.8, J=1022647, K=1200602, L=765520, M=330438, N=196173, O=235725, P=481850  fmt #,##0
    H  EMPTY (no value, no formula)
[159] A="SLE" | B="Sierra Leone" | C="AFRO" | D="Low"
    G,J:R  entered values: G=908941, J=783674, K=621790.5, L=459907, M=1395039, N=1732842, O=430985, P=494492, Q=2347298.11, R=3272000  fmt #,##0
    H:I  EMPTY (no value, no formula)
[160] A="SLV" | B="El Salvador" | C="AMRO" | D="Low-Mid"
    E:P,R  entered values: E=8921325.6, F=7764996.066, G=6053675.387, H=8392691.652, I=12542732, J=14987726, K=10080587, L=11255896, M=9987957, N=14698227, O=8566550, P=7487630, R=15059426.97  fmt #,##0
    Q  EMPTY (no value, no formula)
[161] A="SMR" | B="San Marino" | C="EURO" | D="Hi"
    P:Q  entered values: P=394411.784, Q=415492.9919  fmt #,##0
[162] A="SOM" | B="Somalia" | C="EMRO" | D="Low"
[163] A="SRB" | B="Serbia" | C="EURO" | D="Up-Mid"
[164] A="SSD" | B="South Sudan" | C="AFRO" | D="Low"
    J,N:P  entered values: J=450000, N=650000, O=383000, P=517653  fmt #,##0
    K:M  EMPTY (no value, no formula)
[165] A="STP" | B="Sao Tome and Principe" | C="AFRO" | D="Low-Mid"
    F:P,R  entered values: F=161214.11, G=108560, H=105191.4, I=453710, J=408456, K=642764, L=770154, M=593496, N=371682, O=554542, P=360072, R=494853  fmt #,##0
    Q  EMPTY (no value, no formula)
[166] A="SUR" | B="Suriname" | C="AMRO" | D="Up-Mid"
    E:J,M:P  entered values: E=88405.08098, F=200000, G=1332072.727, H=1224500, I=1173000, J=1152000, M=334810.63, N=253744, O=241007, P=342331  fmt #,##0
    K:L  EMPTY (no value, no formula)
[167] A="SVK" | B="Slovakia" | C="EURO" | D="Hi"
[168] A="SVN" | B="Slovenia" | C="EURO" | D="Hi"
    E:G  entered values: E=8161727.775, F=11650219.3, G=12500000  fmt #,##0
[169] A="SWE" | B="Sweden" | C="EURO" | D="Hi"
[170] A="SWZ" | B="Eswatini" | C="AFRO" | D="Low-Mid"
    E:R  entered values: E=1059510, F=451595.7, G=761743.5996, H=1375705.7, I=1989667.8, J=2526004.8, K=2291836.973, L=2065209.31, M=1836209.369, N=3432557.135, O=3085782.613, P=3556607.339, Q=2988625.98, R=3686680.463  fmt #,##0
[171] A="SYC" | B="Seychelles" | C="AFRO" | D="Hi"
    E:R  entered values: E=30645, F=31250, G=14706, H=60000, I=47781, J=35982, K=75971, L=222654.46, M=369337.92, N=80498, O=40973, P=345494, Q=120157.76, R=270995.9  fmt #,##0
[172] A="SYR" | B="Syria" | C="EMRO" | D="Low"
    E,H,O:R  entered values: E=20960481.2, H=21409516.96, O=11551874.46, P=7267456, Q=7267456, R=7267456  fmt #,##0
    F:G,I:N  EMPTY (no value, no formula)
[173] A="TCD" | B="Chad" | C="AFRO" | D="Low"
    E:R  entered values: E=727600, F=860686.2839, G=1880343.142, H=2900000, I=3936645, J=369710.3699, K=3621316.178, L=3068877.014, M=2091084, N=2842645.85, O=2313203.859, P=1664641.255, Q=2719286, R=2334052  fmt #,##0
[174] A="TGO" | B="Togo" | C="AFRO" | D="Low"
    F:R  entered values: F=305769, G=433414.96, H=512437, I=4347640, J=4756485, K=5610776, L=5352552, M=920000, N=4487282, O=4389546, P=4798970, Q=1090902, R=1339118  fmt #,##0
[175] A="THA" | B="Thailand" | C="SEARO" | D="Up-Mid"
    G:O  entered values: G=21228758.48, H=38612504.01, I=25247982.53, J=21790975.46, K=40572264.08, L=26976826.8, M=45428189.24, N=58476598.6, O=74226484.5  fmt #,##0
[176] A="TJK" | B="Tajikistan" | C="EURO" | D="Low"
    F:R  entered values: F=188167, G=195772, H=1235513.421, I=1213747, J=1489018, K=892140, L=1008070, M=1124000, N=1257264, O=1206781, P=1376936, Q=1523893, R=1820223  fmt #,##0
[177] A="TKM" | B="Turkmenistan" | C="EURO" | D="Up-Mid"
    M:Q  entered values: M=3557190, N=3574780, O=7482677, P=6600902, Q=6929374  fmt #,##0
[178] A="TLS" | B="Timor-Leste" | C="SEARO" | D="Low-Mid"
    E,I:R  entered values: E=465000, I=927794, J=160178, K=224697, L=354684, M=701705, N=684356, O=498982, P=438573, Q=594233.3333, R=2350891  fmt #,##0
    F:H  EMPTY (no value, no formula)
[179] A="TON" | B="Tonga" | C="WPRO" | D="Up-Mid"
    F:R  entered values: F=43127.5052, G=46334.43163, H=44236.91325, I=47220, J=57838.53909, K=58156.17025, L=50740.98755, M=46741, N=43724, O=47068.66252, P=45331.47673, Q=40240.16266, R=39310.13971  fmt #,##0
[180] A="TTO" | B="Trinidad and Tobago" | C="AMRO" | D="Hi"
    K:P  entered values: K=2164742, L=2601000, M=2065287.1, N=2665000, O=956421, P=1458871  fmt #,##0
[181] A="TUN" | B="Tunisia" | C="EMRO" | D="Low-Mid"
    E:P  entered values: E=3756574.3, F=3075354, G=2393314.944, H=2222222.222, I=2737437, J=5993466, K=5762242.204, L=5826455.692, M=5890669.18, N=5525960.289, O=5684270.214, P=5166516.838  fmt #,##0
[182] A="TUR" | B="Turkey" | C="EURO" | D="Up-Mid"
    G:O  entered values: G=307332492, H=285606635.2, I=263880778.4, J=237021434.6, K=226614573.2, L=239758628.7, M=200000000, N=230000000, O=225120685.7  fmt #,##0
[183] A="TUV" | B="Tuvalu" | C="WPRO" | D="Up-Mid"
    E:F,H:K  entered values: E=2000, F=2000, H=3541, I=5081.300813, J=5081.300813, K=5081.300813  fmt #,##0
    G  EMPTY (no value, no formula)
[184] A="TZA" | B="Tanzania" | C="AFRO" | D="Low"
    E:O,Q:R  entered values: E=5600000, F=7585877, G=8715798.97, H=5907168.47, I=8136761.735, J=10366355, K=5934559, L=5565920, M=15443664, N=23941551, O=17354840, Q=10347067, R=8240154  fmt #,##0
    P  EMPTY (no value, no formula)
[185] A="UGA" | B="Uganda" | C="AFRO" | D="Low"
    E:I,L:R  entered values: E=3500000, F=2965117, G=4934784.125, H=3605904, I=2924088, L=4987097, M=16150943, N=15616849, O=15082754, P=12085219, Q=13522749.95, R=18369565.39  fmt #,##0
    J:K  EMPTY (no value, no formula)
[186] A="UKR" | B="Ukraine" | C="EURO" | D="Low-Mid"
    E:J,O:P  entered values: E=35097881.19, F=43132940.59, G=51168000, H=42742303.63, I=42742303.63, J=34316607.26, O=23072168, P=14953535.63  fmt #,##0
    K:N  EMPTY (no value, no formula)
[187] A="URY" | B="Uruguay" | C="AMRO" | D="Hi"
    E:P  entered values: E=3462834, F=4000130, G=3676159.12, H=5022034, I=7461751, J=8539306, K=8232938.875, L=7926571.75, M=10095811.53, N=9001508, O=10082900, P=11175289.27  fmt #,##0
[188] A="USA" | B="United States of America" | C="AMRO" | D="Hi"
[189] A="UZB" | B="Uzbekistan" | C="EURO" | D="Low-Mid"
    E:R  entered values: E=872953.4674, F=1297377, G=1460072.916, H=3068999.079, I=5864970, J=5872620, K=5724739, L=9366500, M=3743.289451, N=8359436, O=9862619, P=24396700, Q=24368010, R=28948010  fmt #,##0
[190] A="VCT" | B="Saint Vincent and The Grenadines" | C="AMRO" | D="Up-Mid"
    F:Q  entered values: F=91842.59259, G=89778.0313, H=87713.47, I=48917.27, J=32226, K=40418, L=43524, M=64922, N=53230, O=67200, P=1640485.185, Q=158701.39  fmt #,##0
[191] A="VEN" | B="Venezuela" | C="AMRO" | D="Up-Mid"
    H:O  entered values: H=28732020.49, I=30977753, J=46141844, K=48081194, L=43684961, M=52108065, N=48585243, O=48136470.01  fmt #,##0
[192] A="VNM" | B="Vietnam" | C="WPRO" | D="Low-Mid"
    E:Q  entered values: E=6883371.169, F=7300000, G=7353000, H=9167000, I=8717900, J=10571840, K=11424520, L=11163000, M=13215076, N=15258863, O=13467943.36, P=11677023.73, Q=16945365.58  fmt #,##0
[193] A="VUT" | B="Vanuatu" | C="WPRO" | D="Low-Mid"
    E:P  entered values: E=45191.28567, F=97620.50031, G=110726.0488, H=110726.0488, I=123831.5973, J=115889.6213, K=107947.6454, L=115783.8044, M=123619.9634, N=91752.23809, O=193726.9373, P=117796.6364  fmt #,##0
[194] A="WSM" | B="Samoa" | C="WPRO" | D="Up-Mid"
    E:K  entered values: E=40000, F=31868, G=23736.8, H=162270.97, I=152174, J=151087, K=150000  fmt #,##0
[195] A="YEM" | B="Yemen" | C="EMRO" | D="Low"
    E:O  entered values: E=3646244.116, F=3417896.862, G=3189549.609, H=4279362.19, I=3964197.181, J=4163224.107, K=5792833.868, L=5969743.604, M=6351589, N=1080698.096, O=651451.4058  fmt #,##0
[196] A="ZAF" | B="South Africa" | C="AFRO" | D="Up-Mid"
    H:I,P,R  entered values: H=79455219.15, I=142835153, P=184399205.2, R=163147837.3  fmt #,##0
    J:O,Q  EMPTY (no value, no formula)
[197] A="ZMB" | B="Zambia" | C="AFRO" | D="Low-Mid"
    E:F,I:R  entered values: E=2432393.037, F=3173350, I=15471172, J=23884005, K=24586672.43, L=25289339.85, M=6180345, N=11273221, O=7139736, P=7339649, Q=5931981.01, R=4081308  fmt #,##0
    G:H  EMPTY (no value, no formula)
[198] A="ZWE" | B="Zimbabwe" | C="AFRO" | D="Low-Mid"
    I:R  entered values: I=996619, J=15337620, K=16062460, L=9000000, M=13303147, N=14514203, O=8634345, P=8826548, Q=7598882, R=7257280  fmt #,##0
```
