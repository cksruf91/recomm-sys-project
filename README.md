# recomm-sys-project

# 개요

## 목적 정의
- 문제 정의 및 접근 방식 설정
- 데이터 전처리 및 탐색
- 주요 변수 정의 및 가설 설정
- 분석 및 모델링 수행
- 결과 해석 및 인사이트 도출
- 문서 구조화 및 전달력

## 결과물
**보고서(PDF 또는 Markdown 형식)**
- 분석 목적 및 배경
- 데이터 설명 및 이해 과정
- 전처리/가설/모델링/결과/한계점
- 결론 및 제안

**코드(Jupyter Notebook, Python Script 등)**
- 주요 로직 및 주석 포함
- 재현 가능하도록 라이브러리 버전 명시
- model.safetensors, config.json, model.pth, model.ckpt 등 산출물

# 1. EDA
EDA 를 수행한다.

# 2. 분석 목적 정의 
* 한정된 시간, 특정 가설에 집중한다.
* 결측치 처리를 뺴지 않는다

# 3. 모델링
* 가설이 설정되면 가설의 증명을 목표로 한다.
* baseline 모델을 만든다
* baseline + 가설 feature 를 추가해서 유의미함을 증명한다.


# 번외: 데이터
### `products.parquet`

| Field            | Description  | Data Type |
|------------------|--------------|-----------|
| id               | 상품 ID        | INT       |
| name             | 상품 이름        | STRING    |
| category         | 상품 카테고리      | STRING    |
| shop_id          | 스토어 ID       | INT       |
| price_original   | 기준가          | INT       |
| price_discount   | 할인가          | INT       |
| fulfillment_type | 배송방법         | STRING    |
| shipping_fee     | 배송비          | INT       |
| shipping_days    | 배송 소요일       | INT       |
| is_advertisement | 광고 여부        | BOOLEAN   |
| created_at       | 상품 생성일       | DATE      |
| updated_at       | 상품 갱신일       | DATE      |

### `attributes.parquet`

| Field      | Description | Data Type |
|------------|-------------|-----------|
| id         | 상품 속성 ID    | INT       |
| product_id | 상품 ID       | INT       |
| key        | 속성키         | STRING    |
| value      | 속성값         | STRING    |

### `reviews.parquet`

| Field      | Description | Data Type     |
|------------|-------------|---------------|
| id         | 리뷰 ID       | INT           |
| product_id | 상품 ID       | INT           |
| rating     | 리뷰 평균 평점    | FLOAT         |
| count      | 리뷰 수        | INT           |
| contents   | 리뷰 요약 샘플    | ARRAY<STRING> |

### `embeddings.parquet`

| Field      | Description   | Data Type     |
|------------|---------------|---------------|
| id         | 리뷰 ID         | INT           |
| product_id | 상품 ID         | INT           |
| vector     | 상품 임베딩(64d)   | ARRAY<FLOAT>  |

### `users.parquet`

| Field  | Description  | Data Type |
|--------|--------------|-----------|
| id     | 유저 ID        | INT       |
| age    | 나이(nullable) | INT       |
| gender | 성별(nullable) | STRING    |

### `log.parquet`

| Field       | Description | Data Type |
|-------------|-------------|-----------|
| user_id     | 유저 ID       | INT       |
| product_id  | 상품 ID       | INT       |
| event_type  | 이벤트 타입      | STRING    |
| event_time  | 이벤트 시간      | DATE      |
