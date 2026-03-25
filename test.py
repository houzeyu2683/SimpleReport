import utility
import asyncio

async def test():
    target = "bbc"
    collection = utility.Collection(target)
    print("開啟瀏覽器...")
    await collection.openBrowser()
    await collection.openPage()
    await collection.accessSite()
    # await collection.saveScreen(path='test.png')
    await collection.parseArticle()
    await collection.saveArticle()
    await collection.closePage()
    await collection.closeBrowser()
    print("關閉完成")

asyncio.run(test())


# print(f"openBrowser 回傳: {result}")
# print(f"browser: {collection.browser}")
# await asyncio.sleep(3)
# group = {}
# for index in range(10):
#     home = 'https://www.bbc.com/zhongwen/topics/c83plve5vmjt/trad'
#     link = f'{home}?page={index+1}'
#     await collection.accessSite(link)
#         # await collection.saveScreen(path='test.png')
#     batch = await collection.getArticle()
#     for key in batch:
#         content = await collection.getContent(batch[key]['link'])
#         batch[key]['content'] = content
#         continue
#     group.update(batch)
#     # link = 'https://www.bbc.com/zhongwen/articles/c1kgx8y478mo/trad'
#     # await collection.getContent(link)
#     continue
    
# group
# print('save')
# folder = pathlib.Path(".data/bbc_zhongwen")
# folder.mkdir(parents=True, exist_ok=True)
# for key, value in group.items():
#     (folder / f"{key}.json").write_text(
#         json.dumps(value, ensure_ascii=False, indent=2),
#         encoding="utf-8"
#     )
#     continue
