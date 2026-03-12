from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

URL = "https://solovl.ru"
results = []

def run_test(name, passed, details=""):
    results.append((name, passed, details))
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {name}" + (f" — {details}" if details else ""))

def main():
    driver = webdriver.Edge()
    try:
        driver.get(URL)
        time.sleep(2)
        run_test("Загрузка главной страницы", "solovl.ru" in driver.current_url or "SOLOCUP" in driver.page_source)
        driver.get(URL + "/kofe-v-zernah-i-molotyj")
        time.sleep(2)
        run_test("Переход в раздел кофе", "кофе" in driver.page_source.lower())
        run_test("Контактная информация в футере", "+7" in driver.page_source or "Владивосток" in driver.page_source)

        driver.get(URL)
        time.sleep(2)
        try:
            inp = driver.find_element(By.CSS_SELECTOR, "input[name='search'], input[type='search']")
            run_test("Поле поиска присутствует", True)
            inp.send_keys("кофе")
            inp.send_keys(Keys.RETURN)
            time.sleep(3)
            run_test("Поиск по слову «кофе»", "кофе" in driver.page_source.lower())
        except Exception as e:
            run_test("Поле поиска", False, str(e)[:50])

        driver.get(URL + "/index.php?route=account/login")
        time.sleep(2)
        run_test("Страница входа загружается", "Войти" in driver.page_source)
        run_test("Поля E-Mail и пароль есть", "email" in driver.page_source.lower() and "Пароль" in driver.page_source)
        run_test("Ссылка на регистрацию", "Регистрация" in driver.page_source or "Продолжить" in driver.page_source)

        driver.get(URL)
        time.sleep(2)
        run_test("Кнопка «Заказать звонок»", "Заказать звонок" in driver.page_source)
        run_test("Контактный телефон на странице", "+7" in driver.page_source)
    except Exception as e:
        run_test("Ошибка выполнения", False, str(e))
    finally:
        driver.quit()
    passed = sum(1 for _, p, _ in results if p)
    print(f"\nИтого: {passed}/{len(results)} тестов пройдено")
    return results

if __name__ == "__main__":
    main()
