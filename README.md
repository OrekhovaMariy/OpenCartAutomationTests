
### Дипломная работа на примере проекта open-cart

#### Цели:
- Автоматизация тест-кейсов
- Возможность запуска на удаленной машине
- Построение отчетности через Allure
- Внедрение логирования для критически важного функционала

#### Задача:
- Создать 5 ui тестов минимум на 15 шагов
- Создать 3 api теста

#### Описание разворачивания open-cart:
- Установить docker
- Установить приложение open-cart согласно инструкции https://hub.docker.com/r/bitnami/opencart 
- Для удаленного запуска при установке open-cart в файле docker-compose.yml указать в атрибуте OPENCART_HOST - ip машины, 
на которой будет развернуто приложение.
- Для работы с БД прописать в файле docker-compose.yml порт:
services:
  mariadb:
    ....
    ports:
      - '3306:3306'
- В docker установить контейнеры selenoid, selenoid-ui и images для браузеров chrome, firefox.
- Для запуска open-cart необходимо запустить созданные контейнеры.

#### Тест-кейсы для ui:
##### Предусловие 1(создание пользователя): 
1.	Перейти на страницу регистрации аккаунта - Открыта страница /index.php?route=account/register
2.	Создать рандомные данные для регистрации пользователя - Данные созданы
3.	Внести данные для регистрации: фамилия, имя, почта, пароль - Необходимые поля заполнены
4.	Согласиться с частной политикой. Нажать кнопку Продолжить - Если пользователь уже существует и не происходит переход на страницу успешного создания пользователя, то вернуться на шаг2

##### Предусловие 2(создание товара):
1.	 Открыть страницу администратора. - Открыта страница /administration
2.	Авторизоваться под пользователем user, пароль bitnami - Открыта страница administration/ index.php?route=common/dashboard
3.	Перейти в раздел Catalog --> Product
4.	Проверить, что товара нет
5.	Создать новый товар

##### Шаги теста Проверка избранного товара
1.	Предусловие 1
2.	Предусловие 2
3.	Открыть страницу авторизации
4.	Заполнить необходимые поля данными пользователя, созданного в предусловии 1. Нажать авторизоваться
5.	Перейти на главную страницу приложения.
6.	Ввести в поисковую строку название товара, созданного в предусловии 2 и нажать кнопку поиска
7.	Перейти в карточку товара
8.	Нажать на кнопку добавления в избранное
9.	Перейти в раздел Избранного товара
10.	Проверить наличие в избранном товара, выбранного на ш.8
11.	Разлогиниться
12.	Перейти на страницу избранного
13.	Авторизоваться под пользователем, созданным в предусловии 1
14.	 Проверить наличие в избранном товара, выбранного на ш.8
15.	 Удалить товар из избранного
16.	 Обновить страницу
17.	 Проверить, что у иконки в верхнем меню количество избра	нного товара равно 0
Постусловие 1
Постусловие 2

##### Шаги теста Проверка корзины
1.	Предусловие 1
2.	Предусловие 2
3.	Открыть страницу авторизации
4.	Заполнить необходимые поля данными пользователя, созданного в предусловии 1. Нажать авторизоваться
5.	Перейти на главную страницу приложения.
6.	Ввести в поисковую строку название товара, созданного в предусловии 2 и нажать кнопку поиска
7.	Кликнуть кнопку add to cart
8.	Кликнуть кнопку корзины
9.	Кликнуть Shopping cart
10.	 Увеличить количество товара. Нажать кнопку обновить
11.	 Кликнуть кнопку корзины
12.	Разлогиниться
13.	Кликнуть Shopping cart
14.	Авторизоваться под пользователем, созданным в предусловии 1
15.	Кликнуть Shopping cart
16.	 Удалить товар
17.	 Кликнуть кнопку корзины
Постусловие 1
Постусловие 2

##### Шаги теста Проверка изменения данных пользователя через страницу администратора
1.	Предусловие 1
2.	Открыть новое окно и перейти на страницу администратора.
3.	Авторизоваться под пользователем user, пароль bitnami
4.	Перейти в раздел Customers --> Customers
5.	Найти пользователя, созданного в предусловии 1 и открыть запись для редактирования
6.	Изменить значение поля email. Нажать сохранить
7.	Вернуться в первое окно и разлогиниться
8.	Авторизоваться под изначальными данными
9.	Авторизоваться под новыми данными
10.	Перейти во второе окно. Изменить значения полей password, confirm. Нажать сохранить
11.	Вернуться в первое окно и разлогиниться
12.	Авторизоваться под данными из п.6
13.	Авторизоваться под новыми данными
14.	Перейти на страницу регистрации аккаунта
15.	Внести данные для регистрации: фамилия, имя, почта, пароль, - как у пользователя из предусловия 1 на шаге10
16.	Согласиться с частной политикой. Нажать кнопку Продолжить
Постусловие 1

##### Постусловие 1 (удаление пользователя):
1.	Удалить созданного в предусловии пользователя через БД, предварительно н	айти его в таблице bitnami_opencart.oc_customer по email.

##### Постусловие 2 (удаление товара): 
1.	Открыть страницу администратора. - Открыта страница /administration
2.	Авторизоваться под пользователем user, пароль bitnami - Открыта страница administration/ index.php?route=common/dashboard
3.	Перейти в раздел Catalog --> Product
4.	Найти товар и удалить

#### API тесты:
##### Предусловие Получение токена для пользователя.
1.	Авторизоваться на ui на странице администратора
2.	Проверить в БД в таблице bitnami_opencart.oc_api_ip в колонке ip наличие айпи 172.19.0.1, если нет, то добавить и сохранить
3.	Найти в БД bitnami_opencart.oc_api в колонке key лежит значение api_token 


##### Работа с корзиной и товаром с количеством больше 1:
1.	Найти в БД товары с количеством больше 1
2.	Рандомно выбрать товар и добавить в корзину через запрос https://172.17.0.1/index.php?route=api/sale/cart.add&api_token=...
3.	Проверить наличие товара в корзине через запрос https://172.17.0.1/index.php?route=api/sale/cart&api_token=...
4.	Увеличить количество товара в корзине через запрос https://172.17.0.1/index.php?route=api/sale/cart.edit&api_token=...
5.	Проверить наличие товара и изменение объема в корзине через запрос https://172.17.0.1/index.php?route=api/sale/cart&api_token=...
Постусловие 

##### Работа с корзиной и товаром с количеством равным 1:
1.	Найти в БД товары с количеством равным 1
2.	Рандомно выбрать товар и добавить в корзину через запрос https://172.17.0.1/index.php?route=api/sale/cart.add&api_token=...
3.	Проверить наличие товара в корзине через запрос https://172.17.0.1/index.php?route=api/sale/cart&api_token=...
4.	Увеличить количество товара в корзине через запрос https://172.17.0.1/index.php?route=api/sale/cart.edit&api_token=... И получить ошибку о невозможности увеличения объема товара
Постусловие 

##### Работа с корзиной и товаром с количеством равным 0:
1.	Найти в БД товары с количеством равным 0
5.	Рандомно выбрать товар и добавить в корзину через запрос https://172.17.0.1/index.php?route=api/sale/cart.add&api_token=... И получить ошибку о невозможности добавления товара

##### Постусловие Удаление товара из корзины.
1.	Удалить товар из корзины через запрос https://172.17.0.1/index.php?route=api/sale/cart.remove&api_token=...
2.	Проверить, что корзина пуста через запрос https://172.17.0.1/index.php?route=api/sale/cart&api_token=...

#### Критерии оценки:
- Задание оформить отдельным merge-request'ом
- В репозитории отсутствуют лишние файлы
- Соблюдается минимальный кодстайл
=======
# Maria Orekhova



## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

- [ ] [Create](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#create-a-file) or [upload](https://docs.gitlab.com/ee/user/project/repository/web_editor.html#upload-a-file) files
- [ ] [Add files using the command line](https://docs.gitlab.com/ee/gitlab-basics/add-file.html#add-a-file-using-the-command-line) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.itfb.tech/21.10.24/maria-orekhova.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

- [ ] [Set up project integrations](https://gitlab.itfb.tech/21.10.24/maria-orekhova/-/settings/integrations)

## Collaborate with your team

- [ ] [Invite team members and collaborators](https://docs.gitlab.com/ee/user/project/members/)
- [ ] [Create a new merge request](https://docs.gitlab.com/ee/user/project/merge_requests/creating_merge_requests.html)
- [ ] [Automatically close issues from merge requests](https://docs.gitlab.com/ee/user/project/issues/managing_issues.html#closing-issues-automatically)
- [ ] [Enable merge request approvals](https://docs.gitlab.com/ee/user/project/merge_requests/approvals/)
- [ ] [Set auto-merge](https://docs.gitlab.com/ee/user/project/merge_requests/merge_when_pipeline_succeeds.html)

## Test and Deploy

Use the built-in continuous integration in GitLab.

- [ ] [Get started with GitLab CI/CD](https://docs.gitlab.com/ee/ci/quick_start/)
- [ ] [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/ee/user/application_security/sast/)
- [ ] [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/ee/topics/autodevops/requirements.html)
- [ ] [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/ee/user/clusters/agent/)
- [ ] [Set up protected environments](https://docs.gitlab.com/ee/ci/environments/protected_environments.html)

***

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Choose a self-explaining name for your project.

## Description
Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
>>>>>>> README.md
