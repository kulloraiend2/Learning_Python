# 
# Install python libraries in RStudio
# Kullo 05.10.1025
# 
# RStudio ise Pythonit ei sisalda ega paigalda. RStudio on arenduskeskkond, mis oskab suhelda sinu arvutisse juba paigaldatud Pythoni versiooniga.
# Et RStudios Pythonit kasutada, pead sa esmalt paigaldama Pythoni oma arvuti operatsioonisüsteemi ja seejärel RStudio lihtsalt leiab selle üles.
# Ametlikult kodulehelt   python.org/downloads/  laadi alla installer.
# NB! Võibolla install.packages("reticulate") paigaldab ka Python'i ?? Ei mäleta ??

# R konsoolilt Install the reticulate package
# The reticulate package provides a comprehensive set of tools for interoperability between Python and R. 
# install.packages("reticulate")

print("Hello, World!")

# RStudio on eelkõige R-i keskkond, mis suhtleb Pythoniga läbi spetsiaalse R-i paketi nimega reticulate.
# Kuidas RStudiost lahkumata Pythoni pakette paigaldada
# Kasutades R-i reticulate paketti
# See on kõige "R-sõbralikum" viis, kuna saad kõike teha otse R-i konsoolis. reticulate pakett on sild R-i ja Pythoni vahel.
# Võib vist teha ka R skripti, mida jooksutada Python pakettide installeerimiseks. 
# R-s:
# install.packages("reticulate")
# Kasuta py_install() funktsiooni. See R-i funktsioon käivitab taustal Pythoni pip käs'u. Paigalda näiteks populaarne pandas pakett:
# reticulate::py_install("pandas")
# Paigalda mitu paketti korraga. Selleks anna pakettide nimed vektorina (c() funktsiooniga):
# reticulate::py_install(c("pandas", "matplotlib", "scikit-learn"))
# See meetod tagab, et paketid paigaldatakse just sellesse Pythoni keskkonda, mida sinu RStudio sessioon parajasti kasutab.See meetod tagab, et paketid paigaldatakse just sellesse Pythoni keskkonda, mida sinu RStudio sessioon parajasti kasutab.

# Install packages pandas jupyter matplotlib
# reticulate::py_install(c("pandas", "jupyter", "matplotlib"))
# In reticulate::py_install(c("pandas", "jupyter", "matplotlib")) :
#   An ephemeral virtual environment managed by 'reticulate' is currently in use.
# To add more packages to your current session, call `py_require()` instead
# of `py_install()`. Running:
#   `py_require(c("pandas", "jupyter", "matplotlib"))`

# If you want to install all of the packages used in the rest of the book Python for Data Analysis, 3rd Edition, Wes McKinney, 
# reticulate::py_install(c("lxml", "beautifulsoup4", "html5lib", "openpyxl", "requests", "sqlalchemy", "seaborn", "scipy", "statsmodels", "patsy", "scikit-learn", "pyarrow", "pytables", "numba"))


import numpy as np
