import os

# Playlist video details
playlist_url = "https://www.youtube.com/playlist?list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH"

videos = {
    1: [
        {"title": "1. Introduction to Marketing Research", "url": "https://www.youtube.com/watch?v=AHpanPHFEGM&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=1"}
    ],
    2: [
        {"title": "2. Problem Formulation and Research Approach", "url": "https://www.youtube.com/watch?v=B3QRYWMlWcA&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=2"}
    ],
    3: [
        {"title": "3. Secondary Data Part1", "url": "https://www.youtube.com/watch?v=4POiYyj4Tkw&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=3"},
        {"title": "4. Secondary Data Part2", "url": "https://www.youtube.com/watch?v=bSf5Ha9X4qE&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=4"},
        {"title": "5. Statista", "url": "https://www.youtube.com/watch?v=5mR82cH4daw&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=5"},
        {"title": "6. Social Explorer", "url": "https://www.youtube.com/watch?v=1E0HNhcv3bU&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=6"},
        {"title": "7. Simmons Quick Report", "url": "https://www.youtube.com/watch?v=3sy7JxY-kqs&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=7"},
        {"title": "8. SimmonsCrosstab", "url": "https://www.youtube.com/watch?v=KQ8M64JqxqU&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=8"}
    ],
    4: [
        {"title": "9. 4 Research Designs and Exploratory Research Part 1", "url": "https://www.youtube.com/watch?v=UUH1GC9Yzyo&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=9"},
        {"title": "10. 4 Research Designs and Exploratory Research Part 2", "url": "https://www.youtube.com/watch?v=Vmoha0J18Pg&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=10"}
    ],
    5: [
        {"title": "11. 5 Descriptive Research", "url": "https://www.youtube.com/watch?v=lOQqEC2kQJ8&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=11"}
    ],
    6: [
        {"title": "12. 6 Causal Research", "url": "https://www.youtube.com/watch?v=wL3IhS19urM&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=12"}
    ],
    7: [
        {"title": "13. 7 Survey Scales", "url": "https://www.youtube.com/watch?v=Su6Irs1m6Bc&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=13"},
        {"title": "14. 7 Survey Scales: Itemized Rating Scales", "url": "https://www.youtube.com/watch?v=p_TgNrTR1vM&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=14"},
        {"title": "15. 7 Reliability and Validity", "url": "https://www.youtube.com/watch?v=8wlhYEeek9s&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=15"},
        {"title": "16. 7 Questionnaire Design", "url": "https://www.youtube.com/watch?v=2js6236JTMI&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=16"}
    ],
    8: [
        {"title": "17. 8. Sampling", "url": "https://www.youtube.com/watch?v=iTX8W-c8Rm8&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=17"},
        {"title": "18. 8. Data Collection", "url": "https://www.youtube.com/watch?v=QC3Kyzlh5SY&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=18"}
    ],
    9: [
        {"title": "19. 9. Software Setup SPSS", "url": "https://www.youtube.com/watch?v=udt8XjniPTY&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=19"},
        {"title": "20. 9. Data Preparation 1", "url": "https://www.youtube.com/watch?v=WJgb-ZeM9JU&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=20"},
        {"title": "21. 9. Data Preparation 2", "url": "https://www.youtube.com/watch?v=RrkEIll7cwY&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=21"}
    ],
    10: [
        {"title": "22. 10 Comparative Analysis - Part 1", "url": "https://www.youtube.com/watch?v=ftJh3l11ti4&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=22"}
    ],
    11: [
        {"title": "23. 11. Comparative Analysis - Part 2", "url": "https://www.youtube.com/watch?v=sHS1xbPZnyI&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=23"}
    ],
    12: [
        {"title": "24. 12 Examine Relationships - Correlation", "url": "https://www.youtube.com/watch?v=5Mzf5OfBETc&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=24"},
        {"title": "25. 12 Examine Relationships Regression", "url": "https://www.youtube.com/watch?v=qb2iX2YCbws&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=25"},
        {"title": "26. 12 Examine Relationships - Simple Regression Exercise", "url": "https://www.youtube.com/watch?v=DDTRnYkAr08&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=26"},
        {"title": "27. 12 Examine Relationships - Multiple Regression Exercise", "url": "https://www.youtube.com/watch?v=d5V7qOsez78&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=27"},
        {"title": "28. 12 Regression Error Metrics", "url": "https://www.youtube.com/watch?v=Je7S8r-4g1Y&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=28"},
        {"title": "29. 12 Examine Relationships - Hotel Data", "url": "https://www.youtube.com/watch?v=eiNfZImkT4Q&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=29"},
        {"title": "30. 12 Examine Relationships - Automatic Variable Selection", "url": "https://www.youtube.com/watch?v=RS3Yeby40zc&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=30"}
    ],
    13: [
        {"title": "31. 13a Predict Categorical Outcome", "url": "https://www.youtube.com/watch?v=tSvqGDF--ao&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=31"},
        {"title": "32. 13b Predict Categorical Outcome", "url": "https://www.youtube.com/watch?v=CBEwgGd3qsI&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=32"}
    ],
    14: [
        {"title": "33. 14a Dimension Reduction", "url": "https://www.youtube.com/watch?v=W2Zi8giK23s&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=33"},
        {"title": "34. 14b Dimension Reduction", "url": "https://www.youtube.com/watch?v=BE95U1_VDV8&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=34"}
    ],
    15: [
        {"title": "35. 15a Data Visualization", "url": "https://www.youtube.com/watch?v=uq3bG2XE5zA&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=35"},
        {"title": "36. 15b Data Visualization. Common Charts with Tableau", "url": "https://www.youtube.com/watch?v=v6RFnMyikBk&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=36"},
        {"title": "37. 15c Data Visualization Exercises", "url": "https://www.youtube.com/watch?v=FPEnaGiFtkw&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=37"}
    ],
    16: [
        {"title": "38. 16a Segmentation", "url": "https://www.youtube.com/watch?v=M6UlH-Mz48E&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=38"},
        {"title": "39. 16b Segmentation", "url": "https://www.youtube.com/watch?v=dwhj9wuRrnY&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=39"}
    ]
}

modules = [
    {
        "num": 1,
        "dir": "01 Introduction to Marketing Research",
        "title": "Introduction to Marketing Research",
        "description": "This module introduces the basic concepts of marketing research, its definition, main users, standard job titles, and essential skills. It explains how research acts as a link between consumers, customers, the public, and the marketer to identify and define marketing opportunities and problems."
    },
    {
        "num": 2,
        "dir": "02 Research Process and Problem Definition",
        "title": "Research Process and Problem Definition",
        "description": "Focuses on the systematic research process, formulating research problems, and determining the appropriate research approach. It covers the key steps of defining the problem, specifying research objectives, and establishing a framework for decision-making."
    },
    {
        "num": 3,
        "dir": "03 Secondary Data",
        "title": "Secondary Data",
        "description": "Explains the differences between primary and secondary data, the criteria for evaluating secondary sources, and where to find them. It explores syndicated data and specific databases/tools like Statista, Social Explorer, and Simmons Crosstabs to locate data quickly and cost-effectively."
    },
    {
        "num": 4,
        "dir": "04 Research Designs",
        "title": "Research Designs",
        "description": "Covers the framework of research design, focusing on exploratory research and qualitative data collection methods. It details qualitative techniques such as focus groups, in-depth interviews, projective techniques, observational methods, and ethnography to discover ideas and insights."
    },
    {
        "num": 5,
        "dir": "05 Descriptive Research",
        "title": "Descriptive Research",
        "description": "Focuses on descriptive research designs used to systematically describe market characteristics, customer demographics, and purchasing behaviors. It answers the 'who, what, when, where, and how' questions of marketing through surveys and observational methods."
    },
    {
        "num": 6,
        "dir": "06 Causal Design",
        "title": "Causal Design",
        "description": "Details causal research design and the concept of scientific causality. It discusses the conditions for inferring causality—concomitant variation, temporal ordering, and ruling out other explanations—and details the structure of experiments, randomized control trials, and A/B testing."
    },
    {
        "num": 7,
        "dir": "07 Survey Scales and Questionnaire Design",
        "title": "Survey Scales and Questionnaire Design",
        "description": "Explores the measurement and scaling process in surveys, comparing comparative and non-comparative scales. It guides you through the step-by-step questionnaire design process, question wording, itemized rating scales, multi-item scales, and the evaluation of reliability and validity."
    },
    {
        "num": 8,
        "dir": "08 Sample Design and Data Collection",
        "title": "Sample Design and Data Collection",
        "description": "Details the sampling design process, outlining differences between sample and census surveys. It covers target population definition, sampling frames, classifications of probability and non-probability sampling techniques, sample size determination, and the management of sampling/non-sampling errors in data collection."
    },
    {
        "num": 9,
        "dir": "09 Data Preparation",
        "title": "Data Preparation",
        "description": "Covers the critical stage of preparing survey data for analysis. It outlines developing a coding schema, labeling, cleaning, and editing data, filtering, transforming variables, and addressing missing values using statistical software such as SPSS."
    },
    {
        "num": 10,
        "dir": "10 Data Summary and Comparative Analysis",
        "title": "Data Summary and Comparative Analysis",
        "description": "Introduces descriptive and inferential statistics used for data summarization and hypothesis testing. It covers frequency distributions, measures of central tendency, comparing a variable against a threshold, and comparing two groups or variables using both parametric and non-parametric tests."
    },
    {
        "num": 11,
        "dir": "11 Compare Multiple Groups",
        "title": "Compare Multiple Groups",
        "description": "Focuses on comparing three or more market segments or groups using Analysis of Variance (ANOVA). It explains the mechanics of one-way ANOVA, two-way ANOVA, and ANCOVA, and touches on advanced topics like repeated measures and MANOVA with practical exercises."
    },
    {
        "num": 12,
        "dir": "12 Examine Relationships",
        "title": "Examine Relationships",
        "description": "Explores examining linear associations between variables using correlation and regression. It covers correlation coefficients, simple and multiple linear regression, the mechanics of estimation, prediction, statistical inference, regression error metrics, and automatic variable selection."
    },
    {
        "num": 13,
        "dir": "13 Predict Categorical Outcome",
        "title": "Predict Categorical Outcome",
        "description": "Focuses on classification modeling techniques, specifically logistic regression. It compares logistic regression with linear regression, describes the mechanics of estimation, prediction, and inference, and demonstrates how to classify binary outcomes in marketing research."
    },
    {
        "num": 14,
        "dir": "14 Dimension Reduction",
        "title": "Dimension Reduction",
        "description": "Explores methods for reducing dataset dimensionality while preserving critical information. It details Principal Components Analysis (PCA) and Factor Analysis, illustrating how to group correlated survey items into latent factors to simplify data interpretation and model fitting."
    },
    {
        "num": 15,
        "dir": "15 Data Visualization",
        "title": "Data Visualization",
        "description": "Focuses on graphical representations of data to identify patterns and communicate insights. It covers visualization principles and provides hands-on exercises in creating charts and dashboards using Tableau."
    },
    {
        "num": 16,
        "dir": "16 Segmentation",
        "title": "Segmentation",
        "description": "Covers segmenting customers to balance tailored needs and economies of scale. It discusses cluster analysis processes, focuses on k-means clustering, and demonstrates how to identify and visualize segments using Tableau."
    }
]

# 1. Generate Root README.md
root_readme_path = "README.md"
root_content = f"""# Marketing Research - Online Class

Welcome to the **Marketing Research (Online Class)** repository. This repository hosts slide presentations, datasets, code, and exercises organized by course module.

The materials in this repository correspond to the lectures and walkthroughs available in this [YouTube Playlist]({playlist_url}).

## Course Overview Videos
- [Welcome Video](https://www.youtube.com/watch?v=n0cw28kmjQQ&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=40)
- [Course Overview](https://www.youtube.com/watch?v=18mjDhNAYmY&list=PLcGApBybpnHdXMRqMEfWWQxvv-SaIFqqH&index=41)

## Modules
Below is the list of modules covered in this class. Click on each link to navigate to the module directory, which contains slide PDFs, relevant datasets, and specific lecture videos.

"""

for mod in modules:
    # Build folder relative link
    # Using raw folder name with %20 for spaces
    folder_link = mod["dir"].replace(" ", "%20")
    # Display double digit prefix in module title list if desired
    num_str = f"{mod['num']:02d}"
    root_content += f"### [{num_str}. {mod['title']}]({folder_link}/)\n"
    root_content += f"{mod['description']}\n\n"

with open(root_readme_path, "w", encoding="utf-8") as f:
    f.write(root_content)
print("Generated root README.md successfully.")

# 2. Generate README.md for each module
for mod in modules:
    mod_dir = mod["dir"]
    if not os.path.exists(mod_dir):
        print(f"Warning: Directory '{mod_dir}' does not exist. Skipping.")
        continue
    
    # Compile folder-specific videos
    mod_vids = videos.get(mod["num"], [])
    video_section = ""
    if mod_vids:
        video_section += "## Lecture & Tutorial Videos\n"
        for v in mod_vids:
            video_section += f"- [{v['title']}]({v['url']})\n"
    else:
        video_section += "## Lecture & Tutorial Videos\n*No specific videos mapped for this module.*"

    module_readme_content = f"""# {mod['title']}

{mod['description']}

## Module Directory Contents
This folder contains the slide deck and any relevant SPSS data files (`.sav`), Excel files (`.xls`/`.xlsx`/`.csv`), or Tableau workbooks (`.twbx`) for exercises:
- Slide Presentation (PDF)
- Empirical Datasets and Software Files (SPSS/CSV/Tableau)

{video_section}

---
[Back to Main Course Directory](../README.md)
"""
    
    mod_readme_path = os.path.join(mod_dir, "README.md")
    with open(mod_readme_path, "w", encoding="utf-8") as f:
        f.write(module_readme_content)
    print(f"Generated README.md for module {mod['num']}: {mod_dir}")

print("All README files generated successfully!")
