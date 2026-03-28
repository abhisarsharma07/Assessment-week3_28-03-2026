*** Settings ***
Library    SeleniumLibrary
*** Variables ***
${url}    https://www.myntra.com/
*** Test Cases ***
Myntra Test
    Open Browser    ${url}  chrome
    Maximize Browser Window
    Sleep    3s
    Mouse Over    xpath=//a[text()='Women']
    Sleep    2s
    Click Element    xpath=//a[text()="Lehenga Cholis"]
    Sleep    4s
    Scroll Element Into View    (//div[@class="vertical-filters-filters"])[2]
    Sleep    2s
    Click Element    xpath=//label[contains(.,'Red')]
    Sleep    2s
    ${accessories}=    Get Text    (//h3[@class='product-brand'])[1]

    Log To Console    Product: ${accessories}
    Close Browser