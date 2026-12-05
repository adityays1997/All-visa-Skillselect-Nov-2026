# Who gets invited? Invitation rates from SkillSelect EOI data

Period: **Jun 2026 to Nov 2026** (last 6 month-end snapshots pooled).

SkillSelect doesn't publish invitation rates, so this uses a proxy:

> **invitation rate** = (INVITED + LODGED) / (SUBMITTED + INVITED + LODGED)

That is: of the EOIs that are still live, what share have been invited (and either not lodged yet, or lodged a visa application). Hidden cells (`<20`) are counted as 10. Groups with few live EOIs are left out. Use these numbers to compare groups. They are not anyone's personal odds, and they say nothing about future rounds. Not migration advice.

## By visa

| visa   | live      | invited_or_lodged   | rate_%   |
|:-------|:----------|:--------------------|:---------|
| 189    | 1,097,401 | 96,493              | 8.8      |
| 190    | 2,423,466 | 106,448             | 4.4      |
| 491FSR | 53,186    | 1,634               | 3.1      |
| 491SNR | 2,603,174 | 76,947              | 3.0      |

## By points score (%)

Blank = fewer than 300 live EOIs at that score.

| points   | 189   | 190   | 491SNR   |
|:---------|:------|:------|:---------|
| 60       | 2.4   | 1.1   | 0.0      |
| 65       | 4.7   | 3.6   | 4.0      |
| 70       | 4.9   | 2.9   | 2.5      |
| 75       | 9.6   | 3.2   | 2.5      |
| 80       | 16.4  | 4.5   | 2.2      |
| 85       | 14.4  | 7.0   | 2.6      |
| 90       | 11.9  | 7.1   | 3.2      |
| 95       | 8.5   | 7.3   | 4.4      |
| 100      | 7.5   | 7.9   | 4.8      |
| 105      | 11.7  | 8.0   | 4.1      |
| 110      |       | 10.9  | 4.5      |
| 115      |       |       | 5.0      |

## By points factor (%)

`Y` = has the factor, `N` = doesn't. English test and partner columns are the points claimed.

| factor                      | value   | 189   | 190   | 491SNR   |
|:----------------------------|:--------|:------|:------|:---------|
| Australian study            | N       | 8.0   | 2.5   | 1.6      |
| Australian study            | Y       | 9.2   | 7.0   | 5.9      |
| Community language (NAATI)  | N       | 8.8   | 4.4   | 2.9      |
| Community language (NAATI)  | Y       | 8.9   | 4.5   | 3.1      |
| English test points         | 0       | 4.4   | 3.4   | 2.8      |
| English test points         | 10      | 7.4   | 3.6   | 2.7      |
| English test points         | 20      | 13.2  | 6.5   | 4.0      |
| Partner points              | 0       | 4.2   | 3.0   | 2.5      |
| Partner points              | 10      | 9.9   | 4.8   | 3.1      |
| Partner points              | 5       | 8.2   | 4.3   | 3.2      |
| Professional Year           | N       | 9.8   | 4.5   | 3.0      |
| Professional Year           | Y       | 1.7   | 2.7   | 2.7      |
| Regional study              | N       | 8.1   | 3.6   | 2.4      |
| Regional study              | Y       | 11.6  | 10.2  | 7.9      |
| Specialist education (STEM) | N       | 8.6   | 4.3   | 2.9      |
| Specialist education (STEM) | Y       | 15.2  | 10.2  | 4.5      |

## 190: by nominated state

| nominated_state   | live    | invited_or_lodged   | rate_%   |
|:------------------|:--------|:--------------------|:---------|
| TAS               | 147,848 | 9,688               | 6.6      |
| QLD               | 250,784 | 14,563              | 5.8      |
| NT                | 128,602 | 7,060               | 5.5      |
| ANY               | 169,701 | 8,320               | 4.9      |
| VIC               | 529,638 | 24,129              | 4.6      |
| WA                | 522,907 | 22,825              | 4.4      |
| SA                | 363,919 | 15,261              | 4.2      |
| NSW               | 576,048 | 22,013              | 3.8      |
| ACT               | 208,964 | 6,979               | 3.3      |

## 190: by state and points (%)

Blank = fewer than 200 live EOIs.

| points   | ACT   | ANY   | NSW   | NT   | QLD   | SA   | TAS   | VIC   | WA   |
|:---------|:------|:------|:------|:-----|:------|:-----|:------|:------|:-----|
| 65       | 4.4   | 2.4   | 1.5   | 8.6  | 2.6   | 2.1  | 12.0  | 0.8   | 3.0  |
| 70       | 2.4   | 2.9   | 1.7   | 5.6  | 3.4   | 2.5  | 6.2   | 2.0   | 3.5  |
| 75       | 3.1   | 3.7   | 2.2   | 5.8  | 4.2   | 3.7  | 5.6   | 2.3   | 3.5  |
| 80       | 3.1   | 5.4   | 4.1   | 4.6  | 7.4   | 4.8  | 4.9   | 4.4   | 4.9  |
| 85       | 4.7   | 10.1  | 7.2   | 5.0  | 10.7  | 7.3  | 6.0   | 7.1   | 6.9  |
| 90       | 4.7   | 9.4   | 7.1   | 4.8  | 9.7   | 8.1  | 5.7   | 9.6   | 6.3  |
| 95       | 4.9   | 9.3   | 6.3   | 4.0  | 10.9  | 7.1  | 4.7   | 10.7  | 6.3  |
| 100      | 11.5  | 8.2   | 5.6   | 11.5 | 10.9  | 9.8  | 9.1   | 13.1  | 5.3  |
| 105      | 22.8  | 11.6  | 5.1   |      | 10.6  | 10.4 | 35.0  | 17.7  | 3.7  |
| 110      |       |       | 13.2  |      | 35.6  |      |       | 24.3  | 32.6 |

## 491SNR: by nominated state

| nominated_state   | live    | invited_or_lodged   | rate_%   |
|:------------------|:--------|:--------------------|:---------|
| NT                | 193,054 | 9,526               | 4.9      |
| TAS               | 187,998 | 8,095               | 4.3      |
| ANY               | 161,588 | 6,229               | 3.9      |
| QLD               | 243,022 | 9,226               | 3.8      |
| NSW               | 504,401 | 15,438              | 3.1      |
| ACT               | 249,565 | 7,312               | 2.9      |
| SA                | 407,023 | 11,502              | 2.8      |
| WA                | 681,881 | 16,665              | 2.4      |
| VIC               | 432,233 | 9,802               | 2.3      |

## 491SNR: by state and points (%)

Blank = fewer than 200 live EOIs.

| points   | ACT   | ANY   | NSW   | NT   | QLD   | SA   | TAS   | VIC   | WA   |
|:---------|:------|:------|:------|:-----|:------|:-----|:------|:------|:-----|
| 65       | 6.3   | 3.3   | 3.2   | 9.6  | 4.8   | 1.5  | 9.8   | 0.8   | 2.0  |
| 70       | 2.5   | 1.7   | 2.2   | 6.5  | 3.1   | 1.3  | 5.0   | 0.7   | 2.0  |
| 75       | 2.9   | 2.4   | 2.0   | 5.7  | 2.9   | 1.6  | 6.0   | 0.9   | 1.7  |
| 80       | 2.2   | 2.5   | 2.2   | 4.5  | 2.6   | 1.9  | 3.6   | 1.6   | 1.7  |
| 85       | 2.8   | 3.3   | 2.5   | 3.8  | 3.4   | 2.8  | 3.3   | 2.2   | 2.0  |
| 90       | 2.7   | 4.6   | 3.7   | 3.8  | 4.7   | 3.5  | 2.8   | 3.1   | 2.8  |
| 95       | 3.6   | 8.2   | 4.7   | 3.5  | 6.4   | 5.3  | 3.0   | 4.5   | 4.2  |
| 100      | 3.6   | 7.6   | 6.5   | 3.9  | 6.3   | 6.8  | 3.1   | 6.5   | 4.1  |
| 105      | 3.5   | 7.5   | 3.5   | 3.3  | 6.3   | 6.4  | 3.5   | 6.1   | 3.8  |
| 110      | 10.5  | 4.7   | 4.0   | 11.2 | 8.9   | 9.5  | 10.2  | 6.9   | 4.1  |
| 115      | 24.9  | 15.2  | 5.8   |      | 24.3  | 10.8 |       | 9.2   | 3.2  |

## 189: occupations with the highest invitation rate

Occupations with at least 500 live EOIs over the period (114 occupations).

| anzsco   | occupation                                    | live   | invited_or_lodged   | rate_%   |
|:---------|:----------------------------------------------|:-------|:--------------------|:---------|
| 271311   | Solicitor                                     | 6,244  | 3,505               | 56.1     |
| 224311   | Economist                                     | 1,640  | 894                 | 54.5     |
| 234313   | Environmental Research Scientist              | 1,124  | 589                 | 52.4     |
| 331212   | Carpenter                                     | 10,896 | 5,591               | 51.3     |
| 234312   | Environmental Consultant                      | 3,441  | 1,757               | 51.1     |
| 331211   | Carpenter and Joiner                          | 626    | 313                 | 50.0     |
| 333411   | Wall and Floor Tiler                          | 1,768  | 860                 | 48.6     |
| 224512   | Valuer                                        | 581    | 280                 | 48.2     |
| 331111   | Bricklayer                                    | 1,845  | 886                 | 48.0     |
| 234711   | Veterinarian                                  | 1,862  | 888                 | 47.7     |
| 341111   | Electrician (General)                         | 2,541  | 1,121               | 44.1     |
| 234914   | Physicist                                     | 609    | 263                 | 43.2     |
| 253999   | Medical Practitioners nec                     | 4,515  | 1,906               | 42.2     |
| 253111   | General Practitioner                          | 5,958  | 2,476               | 41.6     |
| 312311   | Electrical Engineering Draftsperson           | 1,326  | 547                 | 41.3     |
| 252712   | Speech Pathologist                            | 1,162  | 479                 | 41.2     |
| 312312   | Electrical Engineering Technician             | 1,610  | 653                 | 40.6     |
| 224711   | Management Consultant                         | 4,951  | 1,969               | 39.8     |
| 139912   | Environmental Manager                         | 1,149  | 451                 | 39.3     |
| 394111   | Cabinetmaker                                  | 1,042  | 404                 | 38.8     |
| 252511   | Physiotherapist                               | 4,508  | 1,595               | 35.4     |
| 251211   | Medical Diagnostic Radiographer               | 1,242  | 440                 | 35.4     |
| 234112   | Agricultural Scientist                        | 2,052  | 704                 | 34.3     |
| 134213   | Primary Health Organisation Manager           | 558    | 187                 | 33.5     |
| 342314   | Electronic Instrument Trades Worker (General) | 685    | 226                 | 33.0     |

## 189: big occupations with the lowest invitation rate

| anzsco   | occupation                                | live   | invited_or_lodged   | rate_%   |
|:---------|:------------------------------------------|:-------|:--------------------|:---------|
| 221113   | Taxation Accountant                       | 11,569 | 60                  | 0.5      |
| 261112   | Systems Analyst                           | 29,727 | 174                 | 0.6      |
| 261399   | Software and Applications Programmers nec | 22,826 | 162                 | 0.7      |
| 233914   | Engineering Technologist                  | 33,634 | 341                 | 1.0      |
| 221112   | Management Accountant                     | 9,763  | 100                 | 1.0      |
| 221213   | External Auditor                          | 19,839 | 226                 | 1.1      |
| 233213   | Quantity Surveyor                         | 6,173  | 70                  | 1.1      |
| 261312   | Developer Programmer                      | 39,144 | 456                 | 1.2      |
| 261311   | Analyst Programmer                        | 32,785 | 422                 | 1.3      |
| 263111   | Computer Network and Systems Engineer     | 21,022 | 303                 | 1.4      |
| 233511   | Industrial Engineer                       | 4,057  | 60                  | 1.5      |
| 233513   | Production or Plant Engineer              | 4,019  | 60                  | 1.5      |
| 261313   | Software Engineer                         | 54,861 | 892                 | 1.6      |
| 233211   | Civil Engineer                            | 51,208 | 982                 | 1.9      |
| 233512   | Mechanical Engineer                       | 44,074 | 850                 | 1.9      |

## 190: occupations with the highest invitation rate

Occupations with at least 500 live EOIs over the period (244 occupations).

| anzsco   | occupation                                 | live   | invited_or_lodged   | rate_%   |
|:---------|:-------------------------------------------|:-------|:--------------------|:---------|
| 271311   | Solicitor                                  | 4,663  | 1,685               | 36.1     |
| 234711   | Veterinarian                               | 1,597  | 575                 | 36.0     |
| 342111   | Airconditioning and Refrigeration Mechanic | 774    | 249                 | 32.2     |
| 253999   | Medical Practitioners nec                  | 3,607  | 1,109               | 30.7     |
| 253111   | General Practitioner                       | 4,994  | 1,476               | 29.6     |
| 334111   | Plumber (General)                          | 831    | 239                 | 28.8     |
| 312311   | Electrical Engineering Draftsperson        | 1,550  | 434                 | 28.0     |
| 333212   | Solid Plasterer                            | 516    | 143                 | 27.7     |
| 333411   | Wall and Floor Tiler                       | 2,626  | 668                 | 25.4     |
| 252712   | Speech Pathologist                         | 1,144  | 286                 | 25.0     |
| 234313   | Environmental Research Scientist           | 1,569  | 387                 | 24.7     |
| 321111   | Automotive Electrician                     | 1,057  | 246                 | 23.3     |
| 331212   | Carpenter                                  | 18,559 | 4,261               | 23.0     |
| 341111   | Electrician (General)                      | 5,017  | 1,150               | 22.9     |
| 234312   | Environmental Consultant                   | 5,151  | 1,151               | 22.3     |
| 224512   | Valuer                                     | 702    | 149                 | 21.2     |
| 224311   | Economist                                  | 2,194  | 452                 | 20.6     |
| 394111   | Cabinetmaker                               | 1,910  | 394                 | 20.6     |
| 254111   | Midwife                                    | 750    | 140                 | 18.7     |
| 234914   | Physicist                                  | 801    | 149                 | 18.6     |
| 332211   | Painting Trades Worker                     | 14,154 | 2,610               | 18.4     |
| 252511   | Physiotherapist                            | 4,938  | 890                 | 18.0     |
| 234516   | Marine Biologist                           | 568    | 100                 | 17.6     |
| 331111   | Bricklayer                                 | 4,290  | 738                 | 17.2     |
| 252411   | Occupational Therapist                     | 5,240  | 893                 | 17.0     |

## 190: big occupations with the lowest invitation rate

| anzsco   | occupation                                | live   | invited_or_lodged   | rate_%   |
|:---------|:------------------------------------------|:-------|:--------------------|:---------|
| 251511   | Hospital Pharmacist                       | 39,534 | 162                 | 0.4      |
| 251513   | Retail Pharmacist                         | 53,003 | 311                 | 0.6      |
| 263112   | Network Administrator                     | 9,345  | 70                  | 0.7      |
| 221112   | Management Accountant                     | 12,008 | 112                 | 0.9      |
| 261314   | Software Tester                           | 18,635 | 196                 | 1.1      |
| 311215   | Pharmacy Technician                       | 13,687 | 157                 | 1.1      |
| 311213   | Medical Laboratory Technician             | 13,225 | 151                 | 1.1      |
| 233213   | Quantity Surveyor                         | 9,122  | 108                 | 1.2      |
| 261399   | Software and Applications Programmers nec | 40,129 | 539                 | 1.3      |
| 261312   | Developer Programmer                      | 79,964 | 1,153               | 1.4      |
| 221113   | Taxation Accountant                       | 10,903 | 165                 | 1.5      |
| 223112   | Recruitment Consultant                    | 9,013  | 140                 | 1.6      |
| 261112   | Systems Analyst                           | 40,753 | 672                 | 1.6      |
| 312212   | Civil Engineering Technician              | 35,734 | 565                 | 1.6      |
| 261311   | Analyst Programmer                        | 53,141 | 880                 | 1.7      |

## 491SNR: occupations with the highest invitation rate

Occupations with at least 500 live EOIs over the period (269 occupations).

| anzsco   | occupation                                 | live   | invited_or_lodged   | rate_%   |
|:---------|:-------------------------------------------|:-------|:--------------------|:---------|
| 271311   | Solicitor                                  | 2,090  | 625                 | 29.9     |
| 334111   | Plumber (General)                          | 580    | 147                 | 25.3     |
| 132411   | Policy and Planning Manager                | 854    | 210                 | 24.6     |
| 342111   | Airconditioning and Refrigeration Mechanic | 922    | 221                 | 24.0     |
| 253999   | Medical Practitioners nec                  | 510    | 110                 | 21.6     |
| 333411   | Wall and Floor Tiler                       | 2,116  | 447                 | 21.1     |
| 321111   | Automotive Electrician                     | 1,110  | 227                 | 20.5     |
| 224512   | Valuer                                     | 647    | 126                 | 19.5     |
| 331212   | Carpenter                                  | 14,195 | 2,743               | 19.3     |
| 234413   | Hydrogeologist                             | 540    | 100                 | 18.5     |
| 394111   | Cabinetmaker                               | 1,698  | 313                 | 18.4     |
| 332211   | Painting Trades Worker                     | 12,686 | 2,297               | 18.1     |
| 253112   | Resident Medical Officer                   | 579    | 100                 | 17.3     |
| 312311   | Electrical Engineering Draftsperson        | 1,656  | 286                 | 17.3     |
| 341111   | Electrician (General)                      | 4,005  | 684                 | 17.1     |
| 141999   | Accommodation and Hospitality Managers nec | 615    | 100                 | 16.3     |
| 234313   | Environmental Research Scientist           | 1,168  | 188                 | 16.1     |
| 234113   | Forester                                   | 507    | 80                  | 15.8     |
| 311111   | Agricultural Technician                    | 2,580  | 402                 | 15.6     |
| 313113   | Web Administrator                          | 1,461  | 226                 | 15.5     |
| 224311   | Economist                                  | 1,816  | 273                 | 15.0     |
| 134211   | Medical Administrator                      | 543    | 80                  | 14.7     |
| 331111   | Bricklayer                                 | 4,483  | 625                 | 13.9     |
| 234914   | Physicist                                  | 720    | 100                 | 13.9     |
| 134499   | Education Managers nec                     | 520    | 70                  | 13.5     |

## 491SNR: big occupations with the lowest invitation rate

| anzsco   | occupation                                | live    | invited_or_lodged   | rate_%   |
|:---------|:------------------------------------------|:--------|:--------------------|:---------|
| 251511   | Hospital Pharmacist                       | 54,528  | 186                 | 0.3      |
| 261314   | Software Tester                           | 21,761  | 91                  | 0.4      |
| 261399   | Software and Applications Programmers nec | 41,014  | 259                 | 0.6      |
| 263211   | ICT Quality Assurance Engineer            | 10,476  | 60                  | 0.6      |
| 261311   | Analyst Programmer                        | 48,430  | 408                 | 0.8      |
| 242111   | University Lecturer                       | 29,111  | 245                 | 0.8      |
| 261312   | Developer Programmer                      | 85,502  | 677                 | 0.8      |
| 251513   | Retail Pharmacist                         | 69,309  | 599                 | 0.9      |
| 223111   | Human Resource Adviser                    | 17,880  | 158                 | 0.9      |
| 311213   | Medical Laboratory Technician             | 12,975  | 121                 | 0.9      |
| 312212   | Civil Engineering Technician              | 41,996  | 432                 | 1.0      |
| 261313   | Software Engineer                         | 125,812 | 1,270               | 1.0      |
| 233513   | Production or Plant Engineer              | 11,756  | 112                 | 1.0      |
| 225113   | Marketing Specialist                      | 41,985  | 464                 | 1.1      |
| 224712   | Organisation and Methods Analyst          | 11,151  | 135                 | 1.2      |
