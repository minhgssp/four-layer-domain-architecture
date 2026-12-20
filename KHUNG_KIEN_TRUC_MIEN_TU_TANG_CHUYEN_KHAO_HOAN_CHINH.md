# Khung Kiến Trúc Miền Tứ Tầng

### Từ Tri thức ngữ nghĩa đến Hành vi có kiểm soát cho phần mềm và tác nhân trí tuệ nhân tạo

*(Tên tiếng Anh: The Four-Layer Domain Architecture Framework)*

---

## Mục lục

- [Lời mở đầu](#lời-mở-đầu)
- [Chương 1. Bốn tầng kiến trúc và ranh giới giữa chưa biết với sai](#chương-1-bốn-tầng-kiến-trúc-và-ranh-giới-giữa-chưa-biết-với-sai)
- [Chương 2. Chuẩn hóa dần theo độ chín và kiến trúc hai mặt](#chương-2-chuẩn-hóa-dần-theo-độ-chín-và-kiến-trúc-hai-mặt)
- [Chương 3. Đồ thị có dấu mốc thời gian và hàng rào logic cho tác nhân trí tuệ nhân tạo](#chương-3-đồ-thị-có-dấu-mốc-thời-gian-và-hàng-rào-logic-cho-tác-nhân-trí-tuệ-nhân-tạo)
- [Chương 4. Quy trình thiết kế sáu bước, ba quy mô áp dụng và mười hai luật bất biến](#chương-4-quy-trình-thiết-kế-sáu-bước-ba-quy-mô-áp-dụng-và-mười-hai-luật-bất-biến)
- [Chương 5. Bốn hồ sơ thực tế và năm tình huống thực hành](#chương-5-bốn-hồ-sơ-thực-tế-và-năm-tình-huống-thực-hành)
- [Tài liệu tham khảo](#tài-liệu-tham-khảo)

---

## Lời mở đầu

Hãy hình dung một buổi sáng thứ Hai đầu tháng rất quen thuộc ở nhiều công ty công nghệ. Phòng kinh doanh gửi báo cáo ghi 12.400 "khách hàng hoạt động". Cùng buổi chiều, phòng tài chính bước vào cuộc họp với bảng tính ghi 4.180 "khách hàng hoạt động". Hai bảng số liệu đều trích từ cùng một hệ thống. Không ai nói dối. Phòng kinh doanh tính cả người vừa mở tài khoản miễn phí. Phòng tài chính chỉ đếm người đã trả tiền và không hoàn đơn trong 30 ngày gần nhất.

Trong hơn nửa thế kỷ phát triển phần mềm, phần lớn dự án lớn không đổ vỡ vì máy chủ chậm hay chọn nhầm ngôn ngữ lập trình. Chúng rạn nứt từ những chỗ vênh nghĩa tưởng như nhỏ nhặt như vậy. Khi hệ thống chỉ có con người vận hành, vài câu hỏi qua bàn làm việc còn tạm vá được độ lệch.

Mọi chuyện đổi khác hoàn toàn khi các mô hình ngôn ngữ lớn *(Large Language Models)* và các tác nhân trí tuệ nhân tạo bắt đầu trực tiếp tham gia chạy công việc. Một tác nhân phần mềm có thể đọc hàng nghìn trang tài liệu và gọi hàng chục lệnh nghiệp vụ trong vài giây. Nếu phần nền phía dưới vẫn là văn bản rời rạc, bảng dữ liệu thiếu định nghĩa rõ và quy tắc chưa phân ranh giới, tác nhân sẽ làm sai ở tốc độ của máy.

Các đo đạc thực nghiệm gần đây cho thấy rủi ro này hoàn toàn có thật. Khảo sát của Divya Vijay và Vignesh Ethiraj *(2025)* ghi nhận các mô hình ngôn ngữ lớn đa dụng đề xuất hành động sai cấu trúc trong khoảng 14,6 phần trăm các thao tác vận hành hạ tầng mạng phức tạp. Nghiên cứu của Du và cộng sự *(2025, trích dẫn trong Tuan và Sanyal, 2026)* còn chỉ ra một nghịch lý khác. Ngay cả khi hệ thống tìm đúng đoạn tài liệu cần thiết, độ chính xác suy luận vẫn tụt từ 13,9 phần trăm đến 85 phần trăm nếu lượng ngữ cảnh nhồi vào vượt quá khả năng xử lý.

Trong bốn thập kỷ qua, giới học thuật và kỹ thuật xây dựng bốn trường phái lớn để giải bài toán nghĩa và hành vi. Đó là **Tri thức ngữ nghĩa** *(Semantic Knowledge)* của quản trị tri thức và **Hệ khái niệm chuẩn** *(Ontology, trong triết học thường gọi là Bản thể học)* của khoa học biểu diễn tri thức. Đi tiếp sau đó là **Đồ thị tri thức** *(Knowledge Graph)* của ngành cơ sở dữ liệu đồ thị và **Thiết kế hướng miền** *(Domain-Driven Design)* của kỹ nghệ phần mềm.

Vấn đề nằm ở chỗ bốn mảnh ghép này thường phát triển tách rời nhau. Nhiều đội ngũ chỉ biết một mảnh, hoặc gom cả bốn thứ vào chung một tên gọi mơ hồ. Hậu quả lặp đi lặp lại qua hết dự án này đến dự án khác. Các bộ phận hiểu nhầm nhau mà không biết. Hệ khái niệm vẽ ra quá trừu tượng nên không ai chịu dùng. Đồ thị dữ liệu nhanh chóng bị cũ và nối sai. Hoặc ranh giới phần mềm bị cắt nhầm khiến một sửa đổi nhỏ làm hỏng dây chuyền sang mảng khác.

Cuốn sách này giới thiệu **Khung Kiến trúc Miền Tứ Tầng** *(The Four-Layer Domain Architecture Framework, phiên bản 1.1)* nhằm kết nối bốn trường phái trên thành một hệ thống lý thuyết và thực hành thống nhất. Tên gọi "Tứ Tầng" phản ánh đúng bản chất của quá trình xây dựng hệ thống tin cậy: không nhảy cóc từ lời nói mơ hồ thẳng xuống cơ sở dữ liệu, mà đi qua bốn lớp kiến trúc tách bạch từ Tri thức ngữ nghĩa, Hệ khái niệm chuẩn, Đồ thị tri thức đến Thiết kế hướng miền. Phiên bản 1.1 mở rộng thêm ba công cụ bổ trợ có điều kiện áp dụng rõ ràng, kèm phân tích phản biện thẳng thắn để người làm nghề tránh áp dụng máy móc: **Phân tích chủ đề** cho dữ liệu định tính, **kiến trúc GraphRAG** làm chỉ mục phụ trợ cho văn bản phi cấu trúc và **bộ ba Ca sử dụng, chuỗi thông tin năm yếu tố cùng Đầu vào – Xử lý – Đầu ra** cho dòng chảy dữ liệu.

Toàn bộ lập luận trong sách dựa trên các công trình nghiên cứu nền tảng từ năm 1979 đến năm 2026, kết hợp với khảo sát bốn công cụ quản trị tri thức phổ biến trên thị trường *(Notion, Coda, Airtable, Fibery)* và phân tích ngược bốn hệ thống vận hành thực tế.

Cuốn sách viết cho bốn nhóm độc giả chính gồm kỹ sư phần mềm, người làm sản phẩm, kiến trúc sư hệ thống và những người đang thiết kế tác nhân trí tuệ nhân tạo. Bạn có thể đọc tuần tự từ Chương 1 đến Chương 3 để nắm chắc nền tảng khái niệm, rồi dùng Chương 4 và Chương 5 như cẩm nang đối chiếu ngay trên dự án đang làm.

---

## Chương 1. Bốn tầng kiến trúc và ranh giới giữa chưa biết với sai

Trong một buổi họp thiết kế phần mềm bệnh viện, bác sĩ nói: "Bệnh nhân này đang theo dõi dị ứng kháng sinh nặng." Ngồi cùng bàn, kỹ sư dữ liệu nghĩ ngay tới bảng danh mục hoạt chất y tế dùng chung với bảo hiểm. Kỹ sư nền tảng lại hình dung hàng triệu mũi tên nối hồ sơ bệnh nhân với lịch sử khám qua nhiều năm. Còn lập trình viên kê đơn chỉ hỏi đúng một điều. Khi bấm nút in đơn thuốc, điều kiện nào buộc phần mềm phải chặn lại ngay?

Bốn người cùng ngồi một phòng. Họ nói về cùng một bệnh nhân, nhưng mỗi người đang nhìn vào một tầng kiến trúc khác nhau.

Sai lầm phổ biến của nhiều đội ngũ là đặt **Tri thức ngữ nghĩa**, **Hệ khái niệm chuẩn**, **Đồ thị tri thức** và **Thiết kế hướng miền** lên bàn cân như bốn cách làm thay thế nhau. Thực tế chúng không cạnh tranh. Chúng nối tiếp thành chuỗi chuyển hóa bốn tầng, đi từ cách con người hiểu nghề sang cách máy móc chạy an toàn:

$$\text{Tri thức ngữ nghĩa} \longrightarrow \text{Hệ khái niệm chuẩn} \longrightarrow \text{Đồ thị tri thức} \longrightarrow \text{Thiết kế hướng miền}$$

Bác sĩ trao đổi với dược sĩ bằng kinh nghiệm lâm sàng, đó là **Tri thức ngữ nghĩa**. Ngành y tế chốt định nghĩa chuẩn thế nào là "dị ứng thuốc" và "chống chỉ định" để nhiều phần mềm hiểu giống nhau, đó là **Hệ khái niệm chuẩn**. Hệ thống ghi nhận từng ca thực tế, chẳng hạn bệnh nhân Nguyễn Văn An mang hồ sơ số 1042 dị ứng Penicillin do bác sĩ Trần Bình khám ngày 12 tháng 3, đó là **Đồ thị tri thức**. Khi phần mềm kê đơn chặn lệnh in vì thiếu xác nhận liều dùng hoặc có xung đột hoạt chất, đó là **Thiết kế hướng miền**.

### Tầng thứ nhất, Tri thức ngữ nghĩa

**Tri thức ngữ nghĩa** *(Semantic Knowledge)* là toàn bộ hiểu biết về ý nghĩa, bối cảnh dùng từ, quy ước trao đổi và các ngoại lệ đời thường trong một nghề. Ikujiro Nonaka và Hirotaka Takeuchi *(1995)* chỉ ra phần lớn vốn hiểu biết này ban đầu ở dạng **tri thức ngầm** *(tacit knowledge)*, nằm trong đầu chuyên gia chứ chưa hề xuất hiện trên giấy tờ quy trình. Lớp này không có biên giới rõ và đổi liên tục theo công việc, khi thiếu thông tin thì con người lấy kinh nghiệm để đoán, vì thế chuyên gia nghiệp vụ mới là người nắm giữ lớp tri thức này.

Rủi ro lớn nhất ở đây là **hiểu nhầm mà không biết**. Phòng tiếp thị và phòng tài chính có thể cùng gật đầu suốt một giờ họp về chỉ số "khách hàng hoạt động". Rời phòng họp, hai bên làm theo hai định nghĩa trái ngược. Để kéo tri thức ngầm ra ánh sáng trước khi chạm vào bảng dữ liệu, giới kiến trúc thường dùng phương pháp **Bão sự kiện** *(EventStorming)* của Alberto Brandolini. Các bên xếp lần lượt từng sự kiện thực tế theo trục thời gian, từ đó lọc ra một **Ngôn ngữ chung thống nhất** *(Ubiquitous Language)* theo đề xuất của Eric Evans *(2003)*.

### Tầng thứ hai, Hệ khái niệm chuẩn

Trong khoa học máy tính, Tom Gruber *(1993)* định nghĩa **Ontology** *(dịch sát học thuật là Bản thể học, còn trong kỹ nghệ phần mềm dễ hiểu hơn là Hệ khái niệm chuẩn)* là **bản đặc tả tường minh, mang tính hình thức về một hệ khái niệm được chia sẻ**. Hiểu đơn giản, đây là bộ từ điển chuẩn hóa mà cả người lẫn máy đều đọc được. Nó quy định rõ lĩnh vực này có những loại khái niệm nào, mỗi loại mang thuộc tính gì và các loại quan hệ nào hợp lệ để máy có thể suy luận logic *(Tổ chức Chuẩn mực Web Toàn cầu, Chuẩn Ngôn ngữ Ontology Web phiên bản hai, 2012)*.

Một Hệ khái niệm chuẩn thường dùng chung cho nhiều phần mềm. Nó thay đổi khá chậm vì đòi hỏi đồng thuận rộng, và gần như không chứa hành vi giao dịch kiểu trừ tiền hay phê duyệt đơn hàng.

Căn bệnh kinh điển của tầng này là **quá trừu tượng nên không ai dùng**. Nhiều nhóm biến việc xây Hệ khái niệm chuẩn thành một luận án triết học với hàng trăm nhánh phân loại rắc rối. Sơ đồ nằm đẹp trong kho tài liệu, còn ngoài đời nhân viên và lập trình viên vẫn quay về làm việc trên các bảng tính tự phát.

### Phân tích chủ đề, công cụ tiền bản thể học cho miền định tính và giới hạn cần biết

Giữa Tầng 1 và Tầng 2 có một bài toán thực tế mà Bão sự kiện *(EventStorming)* không giải quyết trọn vẹn. Bão sự kiện rất mạnh khi mổ xẻ chuỗi hành động theo thời gian. Nhưng khi nguyên liệu đầu vào là hàng trăm cuộc phỏng vấn khách hàng, phản hồi mở hay ghi chú nghiên cứu thị trường nằm rời rạc, đội ngũ làm thế nào để chắt lọc khái niệm mà không suy diễn cảm tính?

Trong nghiên cứu định tính, phương pháp nền tảng cho bài toán này là **Phân tích chủ đề** *(Thematic Analysis)* do Virginia Braun và Victoria Clarke hệ thống hóa năm 2006. Quy trình gồm sáu bước quen thuộc: đọc làm quen dữ liệu, gắn mã ban đầu cho từng đoạn dữ kiện, gom mã thành các chủ đề ứng viên, đối chiếu lại chủ đề với dữ liệu gốc, định nghĩa tên chuẩn và tổng hợp báo cáo. Khi kết hợp với mô hình ngôn ngữ lớn trong công trình thực nghiệm **DeTAILS** (*Deep Thematic Analysis with Iterative LLM Support*) của Ansh Sharma, Karen Cochrane và James Wallace *(2025, thử nghiệm cùng 18 nhà nghiên cứu định tính tại Đại học Waterloo)*, mô hình đóng vai đối tác hỗ trợ gắn mã sơ bộ và gom cụm rất nhanh trên kho văn bản lớn, trong khi con người giữ quyền phán quyết diễn giải cuối cùng.

**Áp dụng Phân tích chủ đề một cách máy móc để tạo Hệ khái niệm chuẩn sẽ dẫn tới sai lệch nghiêm trọng.** Có ba rào cản lớn cần nhìn thẳng:
1. **Chủ đề diễn giải không phải là lớp khái niệm hình thức:** Một chủ đề trong Phân tích chủ đề phản tư thường mang sắc thái cảm nhận và cố ý cho phép chồng lấn, chẳng hạn "nỗi lo phát sinh chi phí ẩn" hay "cảm giác thiếu minh bạch". Ngược lại, Hệ khái niệm chuẩn đòi hỏi phân loại rạch ròi, không chồng lấn để máy tính và lập trình viên thực thi được. Nhấc thẳng chủ đề sang làm thực thể sẽ đẻ ra một hệ khái niệm cảm tính không lập trình được.
2. **Kém hiệu quả ở miền nghiệp vụ chuẩn hóa từ trên xuống:** Với ngân hàng, kế toán, luật pháp hay vận hành kho vận, khái niệm chuẩn đến từ văn bản quy phạm, hợp đồng và luật giao dịch chứ không đến từ phỏng vấn cảm nhận.
3. **Nguy cơ làm phẳng các ngoại lệ đắt giá:** Chính nhóm tác giả *DeTAILS* *(2025)* cảnh báo mô hình ngôn ngữ lớn hay cắt vụn dữ liệu hoặc gộp các ngoại lệ hiếm thành nhãn chung chung, trong khi với phần mềm thì ngoại lệ hiếm lại là nơi phát sinh lỗi nặng nhất.

Trong Khung Kiến trúc Miền Tứ Tầng, Phân tích chủ đề chỉ đóng vai **công cụ tùy chọn ở bước tiền bản thể học** cho các miền dữ liệu định tính *(nghiên cứu thị trường, phân khúc người dùng, tiếng nói khách hàng)*. Mọi mã và chủ đề rút ra bắt buộc phải đi qua **bộ lọc bốn phân loại gUFO** *(tách rõ đâu là Bản chất gốc, đâu là Vai trò, đâu chỉ là nhận xét tình huống)* trước khi bước vào Tầng 2.

### Tầng thứ ba, Đồ thị tri thức

Trong công trình tổng quan dài 135 trang trên tạp chí *ACM Computing Surveys*, Aidan Hogan và 17 đồng tác giả *(2021)* định nghĩa **Đồ thị tri thức** *(Knowledge Graph)* là cấu trúc dữ liệu dạng đồ thị nhằm tích lũy và truyền tải tri thức về thế giới thực. Các **nút** đại diện cho thực thể cụ thể. Các **cạnh có hướng** biểu diễn mối liên kết giữa chúng. Nếu Hệ khái niệm chuẩn nói ở tầng loại hình *(bác sĩ kê đơn cho bệnh nhân)* thì Đồ thị tri thức lưu dữ liệu đang diễn ra hằng ngày *(bác sĩ nào, kê đơn gì, cho ai, vào lúc nào)*.

Hogan và cộng sự *(2021)* phân biệt hai cách biểu diễn phổ biến. Cách thứ nhất là đồ thị bộ ba *Chủ thể, Quan hệ, Đối tượng* theo chuẩn Khung Mô tả Tài nguyên *(Resource Description Framework)*, mạnh ở việc chia sẻ dữ liệu liên tổ chức và nối thẳng với suy diễn logic. Cách thứ hai là **Đồ thị thuộc tính có nhãn** *(Labeled Property Graph)*, cho phép gắn thuộc tính và dấu mốc thời gian ngay lên từng nút lẫn từng cạnh, rất nhẹ khi dựng ứng dụng thực tế *(như Neo4j hoặc dựng bằng hai bảng nút và cạnh trên cơ sở dữ liệu quan hệ)*.

Đồ thị tri thức đổi liên tục theo nhịp dữ liệu đổ về và tự nó không chạy giao dịch nghiệp vụ. Rủi ro chí mạng ở đây là **dữ liệu cũ và liên kết sai**. Một đồ thị có cả triệu mối nối nhưng ba mươi phần trăm đã lỗi thời sẽ kéo cả người lẫn tác nhân phần mềm vào những quyết định sai có vẻ rất hợp lý.

### Tầng thứ tư, Thiết kế hướng miền

Được Eric Evans hệ thống hóa năm 2003, **Thiết kế hướng miền** *(Domain-Driven Design)* là phương pháp xây phần mềm xoay quanh hành vi nghiệp vụ thay vì xoay quanh bảng cơ sở dữ liệu. Tầng này trả lời trực diện một câu hỏi: "Phần mềm phải hành xử ra sao?"

Phương pháp này đứng trên bốn trụ cột thực hành *(Evans, 2003; Vernon, 2013)*:
- **Ngữ cảnh tách biệt** *(Bounded Context)* là đường ranh giới rõ ràng nơi mỗi thuật ngữ chỉ mang đúng một nghĩa. Từ "đơn hàng" ở bán hàng, kho vận và hóa đơn không cần giống hệt nhau. Cắt ranh giới rành mạch giúp mỗi nhóm làm chủ mô hình của mình và chỉ dịch dữ liệu ở cửa giao tiếp.
- **Cụm dữ liệu nhất quán** *(Aggregate)* là nhóm đối tượng nghiệp vụ phải biến đổi đồng bộ như một khối để bảo toàn tính đúng đắn.
- **Lệnh** *(Command)* và **Sự kiện miền** *(Domain Event)* tách bạch ý định với thực tế. Một Lệnh *(yêu cầu hủy đơn hàng)* có thể bị từ chối nếu sai điều kiện. Một Sự kiện *(đơn hàng đã hủy lúc 14 giờ 05 phút)* là chuyện đã xảy ra nên không bao giờ sửa ngược quá khứ.
- **Luật bất biến** *(Invariant)* là điều kiện nghiệp vụ bắt buộc luôn đúng sau mỗi thao tác. Ví dụ, tổng tiền phân bổ thanh toán không bao giờ được vượt giá trị hóa đơn.

Đội sản phẩm sở hữu tầng này và cập nhật theo từng tính năng. Rủi ro lớn nhất là **cắt sai ranh giới**: cắt quá rộng khiến các nhóm liên tục đụng mã của nhau, còn cắt quá vụn đẩy một nghiệp vụ bình thường đi vòng qua năm dịch vụ khác nhau.

### Ranh giới giữa chưa biết và sai, Thế giới mở đối lập Thế giới đóng

Nhiều cuộc tranh cãi kéo dài giữa lập trình viên và người làm dữ liệu chỉ xoay quanh một câu hỏi ngắn. *Khi hệ thống không tìm thấy dữ liệu, điều đó nghĩa là gì?*

**Nguyên tắc thế giới đóng** *(Closed World Assumption)* trả lời dứt khoát: cái gì không có trong hồ sơ nghĩa là **sai** hoặc **không tồn tại**. Đây là nền tảng của cơ sở dữ liệu giao dịch, phân quyền bảo mật, chuẩn kiểm tra cấu trúc đồ thị *Shapes Constraint Language* của Tổ chức Chuẩn mực Web Toàn cầu *(2017)* và toàn bộ Thiết kế hướng miền. Hành khách đứng ở cửa lên máy bay mà hệ thống không thấy xác nhận thanh toán vé, phần mềm phải chặn lại ngay. Nó không thể đoán "biết đâu khách đã trả tiền ở đâu đó".

Ngược lại, **Nguyên tắc thế giới mở** *(Open World Assumption)* cho rằng thông tin vắng mặt trong hồ sơ chỉ có nghĩa là **chưa biết** *(unknown)*, được áp dụng trong Chuẩn Ngôn ngữ Ontology Web phiên bản hai *(2012)* và hoạt động khám phá tri thức. Khi hồ sơ bệnh nhân mới nhập viện chưa có dòng nào về dị ứng thuốc gây tê, hệ thống ghi nhận trạng thái là "chưa có thông tin khai báo về tình trạng dị ứng" thay vì mặc định rằng bệnh nhân không bị dị ứng.

Sự cố nổ ra khi hai nguyên tắc bị dùng nhầm chỗ. Đem thế giới đóng vào vùng khám phá tri thức, trợ lý thấy kho chưa ghi đối thủ ở thị trường mới sẽ kết luận "không có đối thủ". Đem thế giới mở vào vùng chạy lệnh, trợ lý thấy thiếu tham số vẫn tự suy đoán rồi ghi đè dữ liệu thật. Do đó, bản thiết kế phân ranh hai vùng độc lập: vùng tra cứu mở trả về trạng thái "chưa biết", vùng giao dịch đóng từ chối khi thiếu điều kiện đầu vào.

### Bốn phân loại của khung gUFO giúp chấm dứt lỗi trộn bảng

Ngay cả nhiều kỹ sư giàu kinh nghiệm cũng hay gọi chung mọi thứ trong hệ thống là "thực thể" rồi dồn vào một bảng dữ liệu, khiến bảng phình to và trạng thái chồng chéo chỉ sau vài tháng. Để tránh lỗi này mà không phải học lý thuyết triết học nặng nề, Khung Kiến trúc Miền Tứ Tầng kế thừa bốn phân loại từ **Khung khái niệm nền tảng tinh giản gUFO** *(gUFO: A Gentle Foundational Ontology for Semantic Web Knowledge Graphs)* của João Paulo Almeida, Giancarlo Guizzardi, Tiago Prince Sales và Claudenir Fonseca *(2026)*, phiên bản nhẹ của chuẩn *Unified Foundational Ontology* đang chuẩn hóa theo mã *ISO/IEC CD 21838-5*.

1. **Bản chất gốc** *(Kind)* là căn tính đi theo đối tượng từ lúc hình thành tới lúc khép lại. Một *Con người*, *Hợp đồng*, *Tài liệu* hay *Hạng mục công việc* dù đổi thuộc tính thế nào vẫn giữ nguyên bản chất gốc đó.
2. **Trạng thái vòng đời** *(Phase)* là chặng tạm thời mà một Bản chất gốc đi qua, như *Bản nháp*, *Đang chờ duyệt*, *Đã phê duyệt*, *Đã lưu trữ*. Thay vì tách thành ba hay bốn bảng thực thể rời nhau để chép dữ liệu qua lại mỗi lần đổi trạng thái, nhóm thiết kế giữ trạng thái vòng đời trực tiếp trên Bản chất gốc.
3. **Vai trò trong quan hệ** *(Role)* là tư cách một đối tượng chỉ mang khi bước vào mối liên hệ cụ thể. Cùng một nhân sự tên Minh có thể là *Người đề xuất* ở phiếu này nhưng là *Người phê duyệt* ở phiếu khác. Mọi luật phân quyền và tách biệt trách nhiệm bắt buộc gắn vào Vai trò, không gắn vào tên cá nhân.
4. **Sự kiện đã xảy ra** *(Event)* là việc đã diễn ra tại một mốc thời gian xác định, như *Ký phê duyệt ngày 19 tháng 12* hay *Phát hành phiên bản 2.0*, nên bảng lưu trữ chỉ ghi nối tiếp các bản ghi mới theo trục thời gian.

### Ba mức độ tin cậy và chuẩn từ điển có cột cấm dùng nhầm

Khi con người, tác nhân trí tuệ nhân tạo và hệ thống vận hành cùng tạo dữ liệu, có ba mức tin cậy không bao giờ được gộp vào một cột đúng sai:

| Mức tin cậy | Tên gọi chuẩn | Ai có quyền xác nhận | Phạm vi sử dụng hợp lệ |
| :---: | :--- | :--- | :--- |
| **Mức 1** | **Nháp hoặc Giả thuyết** | Tác nhân phần mềm hoặc con người đang thăm dò | Chỉ dùng để thảo luận và gợi ý. Cấm dùng làm căn cứ tự động phát lệnh. |
| **Mức 2** | **Khai báo chính thức** | Chỉ con người có thẩm quyền | Đại diện cho ý định chính thức của tổ chức. Tác nhân phần mềm không được tự gán nhãn này. |
| **Mức 3** | **Kiểm chứng thực tế** | Hệ thống đo đạc khách quan hoặc nhật ký vận hành thật | Đại diện cho sự thật đang diễn ra ngoài thực tế. |

Khoảng cách giữa **Khai báo chính thức** *(Mức 2)* và **Kiểm chứng thực tế** *(Mức 3)* gọi là **độ lệch hệ thống** *(Drift)*. Đi cùng ba mức tin cậy là chuẩn biên soạn từ điển. Bảng giải thích hai cột gồm *Tên từ* và *Định nghĩa* thường để lọt nhiều cặp từ gần nghĩa dễ dùng lẫn, nên bảng thuật ngữ đầy đủ bổ sung thêm hai cột là **Cấm dùng thay cho** và **Điểm hay nhầm**:

- **Bản sửa nháp** *(Revision)* là trạng thái đang biên tập liên tục trên mặt soạn thảo, **cấm dùng thay cho** *Phiên bản* *(Version)*.
- **Phiên bản** *(Version)* là ảnh chụp cố định tại mốc phát hành để đối chiếu kiểm toán, **cấm dùng thay cho** *Bản sửa nháp* hay *Trạng thái*.
- **Đề xuất thay đổi** *(Proposal)* là gói thay đổi có cấu trúc đang chờ kiểm tra và duyệt, **cấm dùng thay cho** *Ghi chú nháp tự do* hay *Lệnh ghi trực tiếp*.
- **Bị thay thế** *(Superseded)* là mục cũ dừng hiệu lực vì có mục mới thay hẳn vai trò của nó, **cấm dùng thay cho** *Đã lưu trữ* *(đóng bình thường khi xong việc)* hay *Đã xóa*.
- **Con trỏ tham chiếu** *(Reference)* là đường dẫn chỉ-đọc trỏ về tài liệu gốc duy nhất mà không chép thuộc tính sang nơi khác, **cấm dùng thay cho** *Bản sao chép* hay *Liên kết kiểm chứng*.

---

## Chương 2. Chuẩn hóa dần theo độ chín và kiến trúc hai mặt

Có một cảnh tượng quen thuộc ở nhiều công ty công nghệ. Ban kiến trúc dành hai tháng xây một hệ thống quản trị tri thức bài bản với hàng chục loại thực thể, biểu mẫu mười lăm trường bắt buộc và quy trình duyệt ba cấp. Ngày ra mắt, cả phòng vỗ tay tán thưởng. Ba tuần sau, nhân viên quay lại ghi chú trên những trang tài liệu rời rạc và nhắn việc qua nhóm chat.

Hệ thống đó không hỏng về kỹ thuật. Nó thất bại vì đụng thẳng vào một quy luật tâm lý đã được chứng minh từ cuối thập niên 1990.

### Nghịch lý hình thức hóa quá sớm của Shipman và Marshall

Năm 1999, hai nhà nghiên cứu Frank Shipman và Catherine Marshall công bố bài báo nổi tiếng trên tạp chí *Computer Supported Cooperative Work* với tựa đề *"Formality Considered Harmful: Experiences, Emerging Themes, and Directions on the Use of Formal Representations in Interactive Systems"*. Phân tích hàng loạt phần mềm tri thức bị người dùng quay lưng, hai tác giả rút ra một kết luận lạnh lùng. **Con người luôn tìm cách lách luật hoặc bỏ cuộc khi phần mềm ép họ khai báo cấu trúc hình thức quá sớm.**

Lực cản đó sinh ra từ những lý do rất đời thường. Chi phí tư duy ở phút đầu quá lớn. Khi người làm sản phẩm đang ghi nhanh cuộc phỏng vấn khách hàng, việc bắt họ dừng tay để chọn đúng một trong tám mươi loại đối tượng và điền mười trường phân loại sẽ làm đứt phăng mạch nghĩ. Thêm vào đó, cấu trúc chốt quá sớm hầu như chắc chắn sẽ sai. Ở giai đoạn đầu, chính đội ngũ cũng chưa phân định nổi đâu là khái niệm trụ cột và đâu là chi tiết nhất thời. Ngoài ra, nhiều quy luật nghiệp vụ chỉ hiện rõ hình hài sau khi lặp lại vài lần ngoài thực tế.

Lời giải mà Shipman và Marshall *(1999)* đề xuất ngày nay gọi là **Chuẩn hóa dần theo độ chín** *(Progressive Formalization)*. Phần mềm phải cho phép tri thức đi vào ở dạng tự nhiên, mềm dẻo trước. Sau đó, hệ thống mở các bậc thang mượt để nâng dần mảnh tri thức đã chín sang cấu trúc chặt chẽ khi nhu cầu phối hợp hoặc tự động hóa thật sự xuất hiện.

### Lộ trình chuẩn hóa dần bốn nấc

Quan sát thực tế cho thấy các dự án không có lộ trình nâng bậc hay lắc lư giữa hai thái cực dở như nhau. Hoặc làm quá chặt từ đầu khiến cả con người lẫn tác nhân phần mềm tắc ngay ở bước khám phá. Hoặc thả lỏng quá lâu đến lúc cần duyệt, người lãnh đạo đọc thẻ việc mà không đủ ngữ cảnh để bấm nút. Khung Kiến trúc Miền Tứ Tầng chia tiến trình hình thức hóa thành bốn nấc rõ ràng.

Ở **Nấc 0, Tri thức tự nhiên**, mọi biên bản họp, phỏng vấn khách hàng và ghi chú rời đi vào vùng thế giới mở hoàn toàn. Không có luật chặn lỗi nào ở đây. Yêu cầu duy nhất là giữ nguyên bản nội dung và ghi lại nguồn gốc xem ai nói, vào ngày nào. Khi một khái niệm hay quyết định lặp lại hai đến ba lần, nó sẵn sàng lên nấc kế tiếp.

Sang **Nấc 1, Khai báo nháp có đánh dấu**, người làm hoặc tác nhân phần mềm gắn nhãn nhận thức sơ bộ như *Giả thuyết*, *Câu hỏi mở* hay *Bản nháp do tác nhân soạn*. Điểm đắt giá ở nấc này là cơ chế **cảnh báo sớm nhưng không chặn**. Hệ thống nhắc ngay nếu đoạn mô tả quá mỏng, thiếu nguồn dẫn hoặc dùng nhầm từ cấm. Chất lượng bản nháp tăng lên mà mạch làm việc không bị ngắt.

Đến **Nấc 2, Thực thể và đồ thị chuẩn hóa**, các khái niệm đã rõ định nghĩa và có chủ sở hữu mới được thăng cấp thành thực thể theo bốn phân loại của khung gUFO, rồi nối vào Đồ thị tri thức. Tại vị trí cũ trong văn bản, hệ thống chỉ để lại một **Con trỏ tham chiếu chỉ-đọc** trỏ về thực thể gốc. Tuyệt đối không chép thuộc tính thành hai bản. Các thay đổi có tính dây chuyền chạy thử trước trên một **Đồ thị ảo trong bộ nhớ** *(Virtual Graph)* để thấy rõ tác động trước khi ghi xuống dữ liệu thật.

Cuối cùng là **Nấc 3, Phiên bản bất biến và hợp đồng kiểm định**. Khi một quy tắc trở thành căn cứ vận hành cho nhiều nhóm hoặc cho công cụ của tác nhân trí tuệ nhân tạo, nó bước vào vùng thế giới đóng. Mọi thay đổi phải vượt qua bộ kiểm định tự động không tốn chi phí suy luận ngôn ngữ và nhận chữ ký duyệt của con người có thẩm quyền. Từ mốc này trở đi, không có sửa đè hay xóa vĩnh viễn. Mọi cập nhật tạo phiên bản mới hoặc đánh dấu bản cũ ở trạng thái *Bị thay thế*, lưu vết đầy đủ trong nhật ký kiểm toán.

### Bốn công cụ thị trường nhìn qua thang đo chuẩn hóa dần

Đặt Notion, Coda, Airtable và Fibery lên cùng một trục giúp ta thấy rõ bài toán cả ngành phần mềm xoay xở suốt mười năm qua.

| Công cụ | Cách nhìn dữ liệu gốc | Điểm mạnh lớn nhất | Ngưỡng gãy khi bài toán phức tạp lên |
| :--- | :--- | :--- | :--- |
| **Notion** | Lấy **Trang văn bản** làm gốc *(Page-First)* | Rào cản nhập liệu gần bằng không ở Nấc 0 và Nấc 1, giúp mọi người thực sự chịu viết. | Khi cần đồ thị nhiều tầng, phân quyền tới từng bản ghi hoặc giữ luật bất biến giao dịch thì cấu trúc nhanh rối. |
| **Coda** | Lấy **Tài liệu kiêm ứng dụng** làm gốc *(Doc-First)* | Đặt bảng dữ liệu, công thức và nút hành động ngay trên cùng mặt trang, rút ngắn đường từ đọc sang làm. | Khi quy mô phình to, công thức đan xen trong tài liệu rất khó kiểm toán và khó cắt ranh giới ngữ cảnh. |
| **Airtable** | Lấy **Bảng quan hệ** làm gốc *(Database-First)* | Chặt chẽ về kiểu dữ liệu và liên kết trong một kho bảng, thuận tiện tự động hóa dạng hàng cột. | Khả năng viết văn bản giải thích yếu. Mỗi kho bảng tách thành ốc đảo khó nối chéo và dễ ép khai báo cứng sớm. |
| **Fibery** | Lấy **Mô hình miền** làm gốc *(Domain-First)* | Đặt đồ thị loại thực thể và **quan hệ hai chiều thực thụ** xuyên nhiều Không gian *(Spaces)* làm xương sống. Mỗi thực thể chứa sẵn một tài liệu văn bản phong phú bên trong. | Vẫn thiếu ba lớp quan trọng cho tác nhân trí tuệ nhân tạo gồm bộ kiểm định luật tất định, phân tách ba mức tin cậy và cổng gọi công cụ có bước người duyệt. |

Nhìn vào bảng trên, ta thấy một hướng đi thực dụng. Không cần chọn cực đoan giữa văn bản tự do và cơ sở dữ liệu cứng. Một hệ thống bền vững lấy sự tự nhiên khi viết của Notion, khả năng gắn hành động của Coda, độ chặt kiểu dữ liệu của Airtable và xương sống đồ thị hai chiều chứa văn bản của Fibery. Sau đó, ta đắp thêm lớp ranh giới Thiết kế hướng miền cùng hàng rào kiểm định cho tác nhân phần mềm.

### Kiến trúc hai mặt và ba cách triển khai thực tế

Từ cuộc đối chiếu trên, **Kiến trúc hai mặt** *(Dual-Face Architecture)* hiện ra rất tự nhiên. Cùng một sự thật nghiệp vụ nhưng cần hai giao diện phục vụ hai đối tượng khác nhau.

**Mặt thứ nhất dành cho con người**, viết bằng văn xuôi mạch lạc để chuyên gia thảo luận và người lãnh đạo nắm tình hình trong vài giây trước khi duyệt. **Mặt thứ hai dành cho máy**, tổ chức thành nút, cạnh có hướng, kiểu dữ liệu rõ ràng và luật bất biến để phần mềm cùng tác nhân truy vấn không đoán mò.

Trong thực tế, kiến trúc hai mặt thường đi theo ba mẫu triển khai:

1. **Thực thể chứa tài liệu** *(như Fibery hay Bách khoa toàn thư sản phẩm gắn đồ thị nhân quả)*: mỗi đối tượng trên đồ thị sở hữu một trang văn bản đi kèm. Mẫu này hợp khi toàn bộ tri thức sống tập trung trong một ứng dụng riêng.
2. **Tệp đĩa là nguồn gốc, đồ thị là lớp phủ**: tài liệu và mã nguồn nằm dưới dạng tệp văn bản thuần trên kho quản lý mã để lập trình viên và tác nhân sửa tự nhiên. Cơ sở dữ liệu đồ thị không chép nội dung mà chỉ giữ mối nối, trạng thái duyệt và **mã băm kiểm tra toàn vẹn** *(SHA-256)*. Mỗi khi tệp gốc bị sửa, hệ thống phát hiện ngay. Đây là mẫu sạch nhất cho các đội kỹ thuật.
3. **Văn bản cộng tác trước, thăng cấp dần lên đồ thị**: đội ngũ cùng soạn tài liệu kiến trúc tự do rồi chọn lọc thăng cấp các khai báo quan trọng lên đối tượng bất biến. Cơ chế **so sánh khác biệt theo ngữ nghĩa** *(Semantic Diff)* giúp bỏ qua những lần chỉnh dấu phẩy hay trình bày thông thường.

### Chặn bệnh lệch đặc tả và đặt cổng giao tiếp giữa các hệ thống

Hầu như mọi dự án phần mềm chạy đủ lâu đều mắc bệnh **lệch giữa đặc tả và mã nguồn**. Tài liệu ghi hệ thống có năm trạng thái và năm mươi loại thực thể. Mã nguồn chạy thật sau vài tháng đã tăng lên tám trạng thái và tám mươi bảy loại thực thể. Với con người, sai lệch đó đã gây phiền toái. Với tác nhân trí tuệ nhân tạo đọc tài liệu để viết mã hay gọi công cụ, đó là nguyên nhân trực tiếp sinh lỗi dây chuyền.

Cách trị tận gốc không phải là nhắc nhân viên "nhớ sửa tài liệu". Giải pháp nằm ở kỷ luật **Tài liệu gốc có thẩm quyền duy nhất** *(Single Authoritative Artifact)*. Mọi kho tri thức cần tách dứt khoát ba vùng tệp:
- **Nguồn thẩm quyền duy nhất:** mỗi sự thật chỉ được sửa tay ở đúng một tệp hoặc một lược đồ gốc. Các tài liệu khác chỉ dẫn chiếu bằng tên cố định kèm liên kết, tuyệt đối không chép cứng số đếm sang nhiều nơi.
- **Bản dẫn xuất sinh tự động:** bảng thống kê số thực thể, danh mục luật hay sơ đồ phụ thuộc phải sinh tự động bằng một lệnh cơ học từ nguồn gốc.
- **Hồ sơ lịch sử đóng băng:** biên bản nghiệm thu hay báo cáo theo ngày phải ghi rõ thời điểm chụp để không nhầm với trạng thái đang chạy.

Cùng nguyên tắc đó, khi tổ chức vận hành nhiều hệ thống cạnh nhau như quản trị sản phẩm, quản trị công việc và kiểm toán năng lực tác nhân, không hệ thống nào được chọc thẳng vào bảng dữ liệu nội bộ của hệ thống khác. Mỗi hệ thống giữ quyền ghi duy nhất cho thẩm quyền của mình. Các bên trao đổi qua **Cổng giao tiếp công khai có phiên bản** bằng mã định danh bất biến. Ngay tại cửa vào phải có một **Lớp chống hỏng** *(Anti-Corruption Layer)* theo Eric Evans *(2003)* để dữ liệu ngoài không bao giờ ghi đè mất ngữ cảnh quan trọng bên trong.

---

## Chương 3. Đồ thị có dấu mốc thời gian và hàng rào logic cho tác nhân trí tuệ nhân tạo

Một trợ lý phần mềm trả lời rất trôi chảy câu hỏi của khách hàng: "Gói cao cấp hiện vẫn giảm ba mươi phần trăm." Chỉ có một rắc rối nhỏ. Chương trình khuyến mãi đó kết thúc từ tháng trước. Tài liệu cũ vẫn nằm lẫn trong kho tìm kiếm cùng chính sách mới và không có ngày hết hiệu lực. Mô hình ngôn ngữ bốc đúng đoạn văn nghe hợp lý nhất rồi trả lời đầy tự tin.

Khi bước từ thử nghiệm hỏi đáp sang vận hành nghiệp vụ thật, phần lớn tác nhân trí tuệ nhân tạo vấp vào hai bức tường lớn. Bức tường thứ nhất là **ngữ cảnh thiếu cấu trúc**. Kỹ thuật tra cứu dữ liệu bổ trợ theo độ tương đồng văn bản *(Retrieval-Augmented Generation)* cắt tài liệu thành nhiều mẩu rời. Nó không hiểu thực thể duy nhất, không biết mốc thời gian nào còn hiệu lực và lúng túng trước các câu hỏi đòi hỏi nhìn toàn cảnh kho dữ liệu *(Edge và cộng sự, 2024; Rasmussen và cộng sự, 2025)*.

Bức tường thứ hai nằm ở **bản chất xác suất của hành động**. Một mô hình ngôn ngữ lớn dự đoán từng từ tiếp theo luôn mang xác suất sai khác không. Lúc nào nó cũng có khả năng đề xuất một thao tác nằm ngoài tập hành động an toàn *(Vijay và Ethiraj, 2025)*. Nếu nối thẳng tác nhân vào cơ sở dữ liệu thật hoặc mở quyền gọi lệnh tùy tiện, chỉ một lần suy đoán nhầm cũng đủ làm hỏng dữ liệu hoặc vi phạm quy định pháp lý.

Từ năm 2024 đến năm 2026, năm nhóm công trình nghiên cứu nổi bật tạo ra lời giải đồng bộ cho cả hai bức tường này.

### Tệp ngữ cảnh có phiên bản cho tầng Tri thức ngữ nghĩa

Trong nghiên cứu thực nghiệm quy mô lớn đầu tiên về tệp hướng dẫn cho tác nhân lập trình (*Context Engineering for AI Agents in Open-Source Software*, trình bày tại hội nghị *Mining Software Repositories 2026*), Seyedmoein Mohsenimofidi, Matthias Galster, Christoph Treude và Sebastian Baltes *(2025)* khảo sát **466 dự án mã nguồn mở**. Các dự án này đều duy trì tệp ngữ cảnh có quản lý phiên bản như `AGENTS.md`.

Phân tích cấu trúc cho thấy ba nội dung mà kỹ sư đưa vào nhiều nhất gồm **quy ước viết mã và đặt tên** *(50 đề mục)*, **hướng dẫn đóng góp và kiểm định** *(48 đề mục)*, cùng **kiến trúc và sơ đồ thành phần** *(47 đề mục)*. Tri thức ngữ nghĩa không còn chỉ để con người đọc với nhau. Nó đã trở thành tệp vận hành trực tiếp cho máy.

Tuy nhiên, nhồi càng nhiều tài liệu vào cửa sổ ngữ cảnh không làm tác nhân thông minh hơn. Nghiên cứu của Du và cộng sự *(2025, trích dẫn trong Tuan và Sanyal, 2026)* cho thấy một con số đáng giật mình. Ngay cả khi hệ thống tìm trúng đoạn văn bản cần thiết, chất lượng suy luận vẫn tụt từ **13,9 phần trăm đến 85 phần trăm** khi độ dài ngữ cảnh bị kéo phình quá tải. Bởi vậy, tệp ngữ cảnh đầu vào phải thật tinh giản, có giới hạn dung lượng chặt và chỉ nạp thêm tài liệu chi tiết khi đúng tác vụ yêu cầu.

### Vai trò thật sự của GraphRAG ở Tầng 3 và lằn ranh cấm dùng làm kho giao dịch chính

Trong hai năm 2024 và 2025, **GraphRAG** nổi lên như một hướng tiếp cận hấp dẫn để biến văn bản thành Đồ thị tri thức. Bài tổng quan dài 41 trang *"Graph Retrieval-Augmented Generation: A Survey"* của Boci Peng và các cộng sự *(2024)* hệ thống hóa kiến trúc này thành ba pha nối tiếp: lập chỉ mục dựa trên đồ thị, truy xuất dẫn đường bằng đồ thị và tạo sinh tăng cường bởi đồ thị.

Trên thực tế triển khai, ba biến thể nổi bật giải quyết ba bài toán rất khác nhau:

| Biến thể kiến trúc | Công trình đại diện | Cách tổ chức đồ thị | Điểm mạnh thực chất | Giới hạn lớn nhất |
| :--- | :--- | :--- | :--- | :--- |
| **Phân cụm cộng đồng phân cấp** | Microsoft GraphRAG *(Edge và cộng sự, 2024)* | Rút trích thực thể và cạnh, phân cụm phân cấp theo thuật toán Leiden rồi tóm tắt từng cộng đồng | Giải xuất sắc câu hỏi tổng hợp toàn cục trên kho văn bản cỡ một triệu từ với độ bao phủ cao | Chi phí lập chỉ mục lớn và chậm khi phải xây lại cộng đồng mỗi lần dữ liệu đổi |
| **Chỉ mục hai tầng cập nhật tăng dần** | LightRAG *(Guo và cộng sự, 2024)* | Gắn khóa hai tầng gồm tầng thực thể chi tiết và tầng chủ đề cao trên kho đồ thị kết hợp kho vectơ | Giảm mạnh chi phí vận hành và có **thuật toán cập nhật tăng dần** nạp tài liệu mới mà không phải lập chỉ mục lại từ đầu | Bản gốc chưa có cơ chế tự đóng mốc hiệu lực khi sự thật mới phủ định sự thật cũ |
| **Đồ thị có dấu mốc thời gian hai chiều** | Zep và Graphiti *(Rasmussen và cộng sự, 2025)* | Lưu ba tầng Tình tiết gốc, Ngữ nghĩa, Cộng đồng kèm hai mốc hiệu lực thời gian trên từng cạnh | Đóng mốc hiệu lực cạnh cũ thay vì xóa; đạt 94,8 phần trăm trên bài kiểm tra truy hồi sâu *(vượt 93,4 phần trăm của MemGPT)*, tăng tới 18,5 phần trăm độ chính xác và giảm 90 phần trăm độ trễ trên *LongMemEval* | Thiết kế lược đồ thời gian và đối soát mâu thuẫn phức tạp hơn kho đồ thị tĩnh |

Dù rất hữu ích cho việc đọc hiểu văn bản lớn, **dùng GraphRAG làm cơ sở dữ liệu lưu trữ chính cho mọi hệ thống là một sai lầm kiến trúc nghiêm trọng**. Bốn lý do dưới đây vẽ rõ lằn ranh đỏ:
1. **Nhầm chỉ mục truy xuất xác suất với cơ sở dữ liệu giao dịch:** GraphRAG dùng mô hình ngôn ngữ lớn rút trích nút và cạnh từ văn bản thô nên tỷ lệ nhiễu, trùng tên thực thể và gán nhầm hướng quan hệ luôn khác không. Không ai được phép lưu sổ cái công việc, công nợ tài chính, hợp đồng hay phân quyền bằng một lớp rút trích xác suất.
2. **Rút trích không có lược đồ phá vỡ Tầng 2:** Nếu thả cho GraphRAG hay LightRAG tự sinh loại thực thể và loại cạnh không bị ràng buộc bởi Hệ khái niệm chuẩn, kho đồ thị sẽ nhanh chóng đầy rác chỉ sau vài tuần nạp tài liệu.
3. **Thiếu quản trị thời gian ở các bản gốc:** Nếu chỉ cập nhật tăng dần mà không kiểm soát dấu mốc hiệu lực như kiến trúc của Zep, chính sách mới và chính sách hết hạn sẽ nằm song song trong cùng đồ thị.
4. **Lãng phí chi phí với dữ liệu đã có cấu trúc:** Khi hệ thống vốn đã thu thập dữ liệu sạch qua biểu mẫu hay lệnh giao dịch chuẩn, đẩy ngược sang văn bản rồi chạy GraphRAG rút trích lại chỉ làm tăng chi phí mô hình ngôn ngữ và tự bơm thêm sai số.

Kết luận thực hành rất dứt khoát. Với dữ liệu giao dịch và luật bất biến, kho lưu trữ gốc phải là cơ sở dữ liệu có cấu trúc chặt *(từ SQLite nhẹ đến Neo4j hay PostgreSQL)*. **GraphRAG chỉ nên đóng vai lớp chỉ mục đọc và khám phá phụ trợ** cho kho văn bản phi cấu trúc lớn *(báo cáo thị trường, kho phỏng vấn, bài nghiên cứu, văn bản quy chế thô)*, và phải chạy theo chế độ **dẫn đường bằng Hệ khái niệm chuẩn** kết hợp cập nhật tăng dần cùng dấu mốc thời gian.

### Lớp ngữ nghĩa đi cùng Lớp hành động có kiểm soát và giao thức công cụ hướng miền

Một đồ thị tri thức dù tươi mới đến đâu cũng mới giúp tác nhân *đọc đúng*. Để tác nhân *làm đúng mà không gây hại*, kiến trúc của **Palantir Foundry** cho nền tảng doanh nghiệp ghép **Lớp ngữ nghĩa** *(mô tả danh từ và mối nối)* với **Lớp hành động có kiểm soát** *(Kinetic Layer, đóng gói các động từ nghiệp vụ)*.

Tác nhân không bao giờ được tự viết lệnh truy vấn hay tự sửa bảng dữ liệu. Mọi thao tác thay đổi trạng thái đều đóng gói thành các **Loại hành động** *(Action Types)* gắn sẵn luật kiểm tra đầu vào, phân quyền, nhật ký kiểm toán và bước chờ người duyệt. Muốn xử lý lô hàng bị trễ, tác nhân chỉ được gọi đúng lệnh *Chuyển tuyến giao vận* đã qua rào chắn nghiệp vụ.

Tư duy này khi đặt vào chuẩn **Giao thức Ngữ cảnh Mô hình** *(Model Context Protocol)* trong hai năm 2025 và 2026 định hình ba quy tắc thiết kế công cụ an toàn:
1. **Mỗi Ngữ cảnh tách biệt ứng với một biên giới máy chủ công cụ riêng:** tách máy chủ Thanh toán khỏi Kho vận để sai sót không lan sang mảng khác.
2. **Đóng gói công cụ theo ý định nghiệp vụ:** chỉ mở các Lệnh mang nghĩa rõ ràng qua Lớp chống hỏng, cấm mở hàm truy vấn hay ghi bảng tùy ý.
3. **Kiểm tra luật ngay tại cửa gọi công cụ:** mọi yêu cầu đổi trạng thái bị chặn kiểm tra với bộ luật cấu trúc trước khi chạm dữ liệu thật. Nếu vi phạm, máy chủ từ chối và trả về mã lỗi tường minh để tác nhân tự sửa ở bước suy luận tiếp theo.

### Kết hợp mạng thần kinh với luật logic hai chiều và bằng chứng tại Việt Nam

Nhiều năm qua, giới nghiên cứu trí tuệ nhân tạo chia thành hai nhánh. Mạng thần kinh thì linh hoạt nhưng khó kiểm chứng. Hệ thống luật logic thì chặt chẽ nhưng cứng nhắc *(Garcez và Lamb, 2023)*. Hai công trình thực nghiệm công bố cuối năm 2025 và giữa năm 2026 cho thấy cách ghép hai phía này mang lại bước nhảy vọt rất rõ.

Công trình thứ nhất là **G-SPEC** (*Graph-Symbolic Policy Enforcement and Control*) của Divya Vijay và Vignesh Ethiraj *(tháng 12 năm 2025)*. Hai tác giả thử nghiệm trên hạ tầng mạng 5G mô phỏng gồm 450 nút và 500 kịch bản sự cố. Kiến trúc gồm ba phần: tác nhân mô hình ngôn ngữ chuyên ngành, Đồ thị tri thức đóng vai trò máy trạng thái thực thi, và bộ luật viết bằng chuẩn kiểm tra cấu trúc đồ thị *Shapes Constraint Language*.

Kết quả rất thuyết phục. Hệ thống **không ghi nhận vi phạm an toàn nào** với hệ khái niệm đã định nghĩa. Tỷ lệ xử lý sự cố thành công đạt **94,1 phần trăm**, vượt mức nền **82,4 phần trăm**. Khi bóc tách đóng góp, kiểm định qua Đồ thị tri thức mang lại **68 phần trăm** mức tăng an toàn, còn chính sách ràng buộc cấu trúc đóng góp **24 phần trăm**. Nhờ cơ chế kế thừa phân cấp, đội ngũ chỉ cần **88 khuôn ràng buộc** để quản lý 450 nút, giảm năm lần số lượng luật so với cách viết kịch bản mệnh lệnh *(trên 450 luật)*. Nhóm còn thêm **rào chắn độ tươi thời gian**, từ chối mọi quyết định dựa trên dữ liệu đo đạc cũ quá **15 giây**.

Công trình thứ hai đặc biệt đáng chú ý với kỹ sư Việt Nam. Tháng 5 năm 2026, Thanh Luong Tuan và Abhijit Sanyal công bố bài nghiên cứu *"Ontology-Constrained Neural Reasoning in Enterprise Agentic Systems"*. Hai tác giả đề xuất **Hệ khái niệm doanh nghiệp ba lớp**: lớp **Vai trò** *(cách chức danh tư duy, chỉ số ưu tiên, phong cách trình bày và quyền phê duyệt)*, lớp **Miền** *(thuật ngữ, công thức chỉ số và quy định pháp lý)* và lớp **Tương tác** *(luồng phối hợp giữa nhiều tác nhân và con người)*.

Điểm sắc bén của bài báo nằm ở khái niệm **sự mất cân bằng giữa kiểm soát đầu vào và đầu ra**. Phần lớn doanh nghiệp hiện nay chỉ dùng hệ khái niệm để lắp ngữ cảnh ở đầu vào mà thả nổi đầu ra. Muốn đạt chuẩn kiểm toán, hệ thống phải chạy kiểm định logic ở cả đầu ra để kiểm tra câu trả lời và cưỡng chế tuân thủ.

Thử nghiệm đối chứng chạy trên **1.800 lượt** xuyên qua năm ngành nghề với ba mô hình ngôn ngữ lớn *(Claude Sonnet 4, Qwen 2.5 72B và Gemma 4 26B)*. Các tác nhân gắn hệ khái niệm vượt trội rõ rệt về độ chính xác chỉ số và tính nhất quán vai trò *(giá trị kiểm định thống kê p nhỏ hơn 0,001)*. Đáng chú ý nhất là kết quả tại thị trường Việt Nam:
- Với các khái niệm tiếng Anh phổ biến đã nằm dày đặc trong dữ liệu huấn luyện gốc, nhồi thêm định nghĩa dài đôi khi gây **chiếm chỗ ngữ cảnh** làm tụt điểm cục bộ.
- Ngược lại, ở các **lĩnh vực đặc thù Việt Nam** như Ngân hàng *(tăng cộng 0,29 điểm)* và Bảo hiểm *(tăng cộng 0,28 điểm)* với các quy định như Thông tư 11 năm 2021 của Ngân hàng Nhà nước về phân loại nợ xấu hay Thông tư 132 năm 2023 của Bộ Tài chính về biên khả năng thanh toán, **mức cải thiện cao gấp đôi trung bình các ngành tiếng Anh** *(trung bình cộng 0,12 điểm)*. Nguyên nhân rất dễ hiểu: dữ liệu pháp lý và nghiệp vụ tiếng Việt có độ phủ thưa trong kho huấn luyện gốc.

---

## Chương 4. Quy trình thiết kế sáu bước, ba quy mô áp dụng và mười hai luật bất biến

Lý thuyết hay đến đâu cũng thành giấy lộn nếu sáng thứ Hai vào phòng họp, bạn vẫn chưa biết bắt đầu vẽ dòng đầu tiên từ đâu. Trước khi đi vào quy trình sáu bước, có một lăng kính thực dụng giúp neo chặt toàn bộ bốn tầng kiến trúc vào nhu cầu sử dụng của con người, kèm theo những giới hạn cần tỉnh táo nhận diện.

### Lăng kính biến đổi thông tin, bộ ba Ca sử dụng – chuỗi năm yếu tố – Đầu vào, Xử lý, Đầu ra và những điểm mù cần tránh

Nhìn từ góc độ dòng chảy dữ liệu, phần lớn thao tác của con người với phần mềm và tác nhân trí tuệ nhân tạo có thể quy về **ba hoạt động cơ bản**: **nạp thông tin mới vào hệ thống**, **truy xuất và tổng hợp thông tin**, hoặc **biến đổi dữ liệu sang trạng thái mới**. Giả định lấy sự biến đổi thông tin làm trung tâm này mang lại một phép thử cắt bỏ phần thừa rất sắc: bất kỳ loại thực thể nào ở Tầng 2 hay cạnh nối nào ở Tầng 3 không tham gia vào ít nhất một luồng nạp, truy xuất hay biến đổi thông tin phục vụ người dùng đều có nguy cơ trở thành kiến trúc thừa.

Để quan sát dòng chảy thông tin từ vĩ mô xuống vi mô, đội thiết kế có thể ghép ba công cụ kinh điển thành một bản phác thảo siêu nhẹ gói trong một trang:
- **Biểu đồ Ca sử dụng** *(Use Case Diagram, Ivar Jacobson, 1992)* chỉ rõ người dùng ở **Vai trò** nào tương tác với hệ thống để đạt mục tiêu thông tin gì, nối thẳng sang lớp Vai trò ở Tầng 2.
- **Khung chuỗi thông tin năm yếu tố** *(Suppliers – Inputs – Process – Outputs – Customers)* vẽ đường đi của thông tin xuyên phòng ban từ Nhà cung cấp, Đầu vào, Quy trình, Đầu ra tới Người thụ hưởng, giúp nhìn ra vị trí đặt Ngữ cảnh tách biệt và Cổng giao tiếp.
- **Mô hình Đầu vào – Xử lý – Đầu ra** *(Input – Process – Output)* kết hợp tư duy **Sơ đồ luồng dữ liệu** *(Tom DeMarco, 1979; Edward Yourdon, 1989)* mổ xẻ từng bước tương tác để phân vai rạch ròi: đoạn xử lý nào giao cho mã nguồn tất định, đoạn nào giao cho mô hình ngôn ngữ lớn, đoạn nào buộc con người phê duyệt, và thao tác đó chạm vào nút, cạnh hay Lệnh nào.

*Ví dụ ngắn trên luồng hoàn tiền:* Khách hàng nạp yêu cầu kèm ảnh minh chứng; nhân viên thẩm định truy xuất lịch sử đơn và đối chiếu chính sách; quản lý tài chính biến đổi trạng thái sang chấp thuận hoặc từ chối. Ở bước thẩm định, mã nguồn tất định kiểm tra hạn 14 ngày theo nguyên tắc thế giới đóng, mô hình ngôn ngữ tóm tắt lý do thành bản nháp, còn con người kiểm chứng và ký duyệt để tạo nút Đề xuất hoàn tiền nối vào Đơn hàng.

**Coi giả định "biến đổi thông tin" là toàn bộ bản chất của phần mềm sẽ đẩy đội ngũ vào ba điểm mù lớn:**
1. **Bỏ sót chiều Cam kết và trách nhiệm pháp lý:** Trong công trình kinh điển *Understanding Computers and Cognition* *(1986)*, Terry Winograd và Fernando Flores chứng minh nhiều hành động trên phần mềm không chỉ là đổi giá trị dữ liệu mà là **hành vi ngôn ngữ tạo cam kết xã hội và pháp lý** *(như ký duyệt chi tiền, chốt hợp đồng, cấp quyền)*. Nhìn thuần bằng luồng thông tin rất dễ quên luật tách quyền đề xuất với phê duyệt và điều kiện từ chối của Thiết kế hướng miền.
2. **Bỏ sót tác động ra thế giới thực không thể đảo ngược:** Khi tác nhân gửi thư điện tử ra ngoài, chuyển tiền hay thay đổi cấu hình mạng hạ tầng, hành động đó tạo hậu quả bên ngoài hệ thống, đòi hỏi chống chạy lặp giao dịch và cổng xác nhận con người thay vì chỉ mô tả như một bước xử lý dữ liệu nội bộ.
3. **Bỏ sót tương tác khám phá phi tuyến và nguy cơ tái sinh quy trình thác nước nặng nề:** Công việc sáng tạo và ghi chú ở Nấc 0 và Nấc 1 không chạy theo đường ống tuyến tính kiểu dây chuyền nhà máy. Lịch sử ngành phần mềm thập niên 1980 đến 2000 cũng cho thấy việc vẽ quá nhiều sơ đồ Ca sử dụng và luồng dữ liệu nhiều tầng trước khi lập trình dễ dẫn tới tê liệt phân tích mà vẫn thiếu khái niệm Cụm dữ liệu nhất quán hay ranh giới Thế giới mở và đóng.

Bộ ba Ca sử dụng, chuỗi năm yếu tố và Đầu vào – Xử lý – Đầu ra chỉ nên dùng ở **dạng siêu nhẹ một trang** để kiểm chứng tính hữu dụng của mô hình miền, và luôn đặt song hành cùng lăng kính **Cam kết và bất biến** *(Tầng 4)* lẫn **Chuẩn hóa dần** *(Chương 2)*.

### Quy trình sáu bước từ tri thức mờ tới đặc tả kỹ thuật

#### Bước 1, Chốt quy mô và vạch rõ phần ngoài phạm vi

Trước khi vẽ bất kỳ sơ đồ thực thể nào, bạn cần làm ba việc ngắn. Chọn đúng một trong ba hồ sơ quy mô ở phần sau *(Cá nhân, Nhóm nhỏ từ hai đến mười lăm người hoặc Doanh nghiệp trên mười lăm người)*. Viết song song hai danh sách **Trong phạm vi** và **Ngoài phạm vi**, chẳng hạn đợt này chỉ làm vòng đời duyệt đơn khiếu nại và bỏ qua hạch toán thuế. Cuối cùng, rà bằng bộ lọc Không cần trí tuệ nhân tạo. Việc nào xử lý sạch bằng quy tắc tất định hoặc truy vấn chuẩn thì giao hẳn cho mã nguồn.

#### Bước 2, Khảo sát dòng chảy thông tin và kéo tri thức ngầm ra ánh sáng

Đọc toàn bộ hồ sơ khảo sát nhu cầu người dùng và văn bản quy định hiện hành. Vẽ nhanh trong một trang bản phác thảo **Ca sử dụng**, **chuỗi thông tin năm yếu tố** và **Đầu vào – Xử lý – Đầu ra** cho các luồng chính để biết người dùng đang nạp, truy xuất hay biến đổi thông tin nào. Song song đó, dùng **Bão sự kiện** *(Brandolini)* cho quy trình nghiệp vụ động, hoặc dùng **Phân tích chủ đề** *(Braun và Clarke, 2006; Sharma và cộng sự, 2025)* nếu đầu vào là kho phỏng vấn và dữ liệu định tính rời rạc, qua đó đánh dấu đầy đủ ngoại lệ đời thực, từ dễ hiểu nhầm và điểm cam kết cần người ký duyệt.

#### Bước 3, Chốt từ điển có cột cấm dùng nhầm và phân bốn tầng

Lập bảng từ điển chung gồm bốn cột: *Thuật ngữ chuẩn*, *Định nghĩa trong ngữ cảnh*, *Cấm dùng thay cho* và *Tình huống hay nhầm*. Tiếp theo, xếp mọi yếu tố ở Bước 2 vào đúng một trong bốn tầng *(Tri thức ngữ nghĩa, Hệ khái niệm chuẩn, Đồ thị tri thức hoặc Thiết kế hướng miền)*. Với từng đối tượng trong Hệ khái niệm chuẩn, gắn rõ loại theo khung gUFO *(Bản chất gốc, Trạng thái vòng đời, Vai trò trong quan hệ hay Sự kiện đã xảy ra)* để không bao giờ trộn bảng.

#### Bước 4, Thiết kế đồ thị có dấu mốc thời gian và ba mức tin cậy

Chốt danh sách tối giản các Bản chất gốc cùng chiều quan hệ nối chúng lại. Bảo đảm không có khái niệm nào đứng cô lập. Thiết kế cơ chế **Không xóa vật lý** kèm dấu mốc thời gian hiệu lực *(Rasmussen và cộng sự, 2025)*. Khi sự thật đổi, bản cũ chuyển sang *Đã lưu trữ* hoặc *Bị thay thế* và giữ đường dẫn ngược về nguồn gốc. Đồng thời tách bạch hẳn ba mức tin cậy *(Nháp hoặc Giả thuyết, Khai báo chính thức, Kiểm chứng thực tế)*.

#### Bước 5, Cắt ngữ cảnh tách biệt và phân vùng thế giới mở với thế giới đóng

Khoanh rõ từng **Ngữ cảnh tách biệt** và chỉ định **Cụm dữ liệu nhất quán** giữ luật bên trong *(Evans, 2003)*. Lập bảng phân vùng rõ ràng. Vùng nào theo **Nguyên tắc thế giới mở** thì thiếu thông tin trả về "Chưa biết". Vùng nào theo **Nguyên tắc thế giới đóng** thì thiếu thông tin bắt buộc phải từ chối giao dịch. Với mỗi **Lệnh** đổi trạng thái, viết kèm ít nhất một **Điều kiện từ chối** và chỉ rõ quyền phê duyệt *(tách Người đề xuất với Người phê duyệt)*. Nếu có từ hai Ngữ cảnh tách biệt trở lên, chốt ngay **Cổng giao tiếp có phiên bản** và **Lớp chống hỏng**.

#### Bước 6, Dịch sang kiến trúc phần mềm, công cụ tác nhân và chạy kiểm định

Ánh xạ từng Ngữ cảnh tách biệt thành một biên giới dịch vụ hoặc một máy chủ công cụ riêng theo Giao thức Ngữ cảnh Mô hình. Biến từng Lệnh ở Bước 5 thành một công cụ hành động theo ý định *(theo Lớp hành động có kiểm soát của Palantir Foundry)*. Tuyệt đối không mở quyền ghi bảng thô. Chuyển các luật bất biến thành bộ kiểm định tất định chạy ở cả đầu vào lẫn đầu ra *(Vijay và Ethiraj, 2025; Tuan và Sanyal, 2026)*. Cuối cùng, chỉ định **Tài liệu gốc có thẩm quyền duy nhất**, chọn một trong ba mẫu Kiến trúc hai mặt và chạy kiểm tra đủ mười hai luật bất biến trước khi bàn giao.

### Điều chỉnh kiến trúc theo ba quy mô đội ngũ

Một khung thiết kế chỉ sống được khi biết tự co giãn. Mang kiến trúc tập đoàn áp vào một người làm độc lập sẽ bóp nghẹt tiến độ ngay tuần đầu tiên.

| Hạng mục thiết kế | Quy mô cá nhân *(1 người)* | Quy mô nhóm sản phẩm *(2 đến 15 người)* | Quy mô doanh nghiệp *(trên 15 người)* |
| :--- | :--- | :--- | :--- |
| **Độ dày hệ khái niệm** | Tối giản, tối đa 10 khái niệm gốc và một vòng đời trạng thái đơn giản | Vừa tay, khoảng 10 đến 30 khái niệm, tách rõ bốn phân loại gUFO | Đủ ba lớp Vai trò, Miền, Tương tác kèm chuẩn liên phòng ban |
| **Lưu trữ và đồ thị** | Một cơ sở dữ liệu nhẹ 2 đến 5 bảng hoặc tệp văn bản kèm chỉ mục đơn giản | Cơ sở dữ liệu có đồ thị quan hệ, chạy thử trên Đồ thị ảo và đối chiếu mã băm | Đồ thị hai chiều thời gian tách nhịp soạn thảo cộng tác với phiên bản bất biến |
| **Bộ kiểm định tự động** | Khoảng 5 đến 15 quy tắc chặn lỗi cấu trúc cốt lõi trước khi ghi | Bộ kiểm định đầy đủ kèm cơ chế miễn trừ có thời hạn | Kiểm định logic hai chiều cả đầu vào lẫn đầu ra cùng rào chắn độ tươi dữ liệu |
| **Cổng phê duyệt** | Chủ hệ thống trực tiếp xác nhận các thao tác nhạy cảm hoặc khó đảo ngược | Tách rõ bản nháp của tác nhân với quyền duyệt trên giao diện chỉ-đọc | Phân quyền theo vai trò chặt chẽ, tách Người đề xuất và Người duyệt, nhật ký bất biến |
| **Dấu hiệu làm quá tay** | Vẽ hơn 15 bảng, tách nhiều cơ sở dữ liệu, viết đặc tả dài hơn mã nguồn | Gom cả khung lý thuyết tham khảo lẫn dữ liệu vận hành vào chung lược đồ cứng | Áp bộ suy luận học thuật nặng khi chưa có người chuyên trách bảo trì |

### Mười hai luật bất biến để thẩm định bản đặc tả miền

Mười hai luật dưới đây chia thành hai nhóm. Mười luật đầu ở mức **Lỗi chặn**, bắt buộc đạt đủ trước khi bàn giao sang lập trình. Hai luật cuối ở mức **Cảnh báo**, bắt buộc rà soát và giải trình.

1. **Luật số 1, Chốt quy mô và phần ngoài phạm vi.** Bản đặc tả phải ghi rõ một trong ba hồ sơ quy mô và có mục *Ngoài phạm vi*. Đạt chuẩn khi ghi "Quy mô nhóm nhỏ 2 đến 15 người, ngoài phạm vi gồm hạch toán thuế và nhân sự kho". Vi phạm khi chỉ viết "thiết kế hệ thống quản trị toàn diện" mà không có điểm dừng.
2. **Luật số 2, Từ điển chung phải có cột cấm dùng nhầm.** Mọi khái niệm quan trọng đều có định nghĩa kèm cột *Cấm dùng thay cho* cho các cặp dễ trộn. Đạt chuẩn khi ghi "Phiên bản là ảnh chụp bất biến đã phát hành, cấm dùng thay cho Bản sửa nháp". Vi phạm khi liệt kê tên bảng mà bỏ trống giải thích nghĩa.
3. **Luật số 3, Tách rạch ròi bốn tầng kiến trúc.** Phải chỉ rõ phần nào thuộc Tri thức ngữ nghĩa, Hệ khái niệm chuẩn, Đồ thị tri thức và Thiết kế hướng miền. Vi phạm khi dồn cả quy trình duyệt, giao diện hiển thị lẫn định nghĩa khái niệm vào một mục chung mang tên "Ontology".
4. **Luật số 4, Phân đúng bốn loại của khung gUFO.** Mỗi đối tượng gắn rõ Bản chất gốc, Trạng thái vòng đời, Vai trò hay Sự kiện. Đạt chuẩn khi *Đề xuất* là Bản chất gốc còn *Nháp, Chờ duyệt, Đã duyệt* là Trạng thái vòng đời gắn trên nó. Vi phạm khi tạo ba bảng tách biệt *Bảng Nháp*, *Bảng Chờ duyệt*, *Bảng Đã duyệt* rồi chép dữ liệu qua lại.
5. **Luật số 5, Phân vùng rõ thế giới mở và thế giới đóng.** Mọi vùng dữ liệu chính nêu rõ hành xử lúc thiếu thông tin: báo "Chưa biết" *(thế giới mở)* hay từ chối giao dịch *(thế giới đóng)*. Vi phạm khi bỏ ngỏ khiến lập trình viên tự coi ô trống là "Không có".
6. **Luật số 6, Tách bạch ba mức độ tin cậy.** Cấm gộp Nháp hay Giả thuyết, Khai báo chính thức và Kiểm chứng thực tế vào chung một trạng thái đúng sai. Vi phạm khi dùng một cột duy nhất cho cả thông tin tác nhân mới suy đoán lẫn số liệu đã kiểm toán.
7. **Luật số 7, Không để thực thể hoặc quan hệ mồ côi.** Mọi khái niệm đã khai báo phải xuất hiện trong ít nhất một quan hệ hoặc một Lệnh. Mọi quan hệ phải nối giữa hai khái niệm đã định nghĩa. Vi phạm khi vẽ thêm thực thể "Chiến lược năm năm" cho đẹp sơ đồ nhưng không nối vào bước vận hành nào.
8. **Luật số 8, Mọi lệnh hành động đều kèm điều kiện từ chối.** Mỗi Lệnh đổi trạng thái bắt buộc nêu rõ trường hợp nào hệ thống phải chặn lại. Đạt chuẩn khi Lệnh *Thay thế hạng mục* bị từ chối nếu mục cũ đã lưu trữ hoặc mã mới bị trùng. Vi phạm khi mở công cụ *Cập nhật bảng bất kỳ* không có rào chắn.
9. **Luật số 9, Không xóa vật lý và giữ dấu vết thời gian.** Mọi thay đổi dữ liệu tri thức đi qua lưu trữ mềm hoặc trạng thái *Bị thay thế*, giữ nhật ký sự kiện và nguồn gốc. Vi phạm khi làm nút xóa vĩnh viễn làm gãy toàn bộ liên kết lịch sử.
10. **Luật số 10, Tách biệt người đề xuất với người phê duyệt.** Hệ thống có tác nhân trí tuệ nhân tạo tham gia ghi dữ liệu phải chỉ rõ điểm chặn con người duyệt và cơ chế ngăn tác nhân tự duyệt đề xuất của mình. Vi phạm khi để tác nhân tự kiểm tra rồi tự chuyển tài liệu sang trạng thái ban hành.
11. **Luật số 11 *(Cảnh báo)*, Chỉ định tài liệu gốc có thẩm quyền duy nhất.** Nêu rõ tệp hoặc lược đồ nào là nguồn duy nhất cho từng nhóm dữ liệu và cách phát hiện lệch *(chẳng hạn đối chiếu mã băm SHA-256)*.
12. **Luật số 12 *(Cảnh báo)*, Khai báo cổng liên ngữ cảnh và lộ trình chuẩn hóa dần.** Khi hệ thống có từ hai Ngữ cảnh tách biệt trở lên, cần chỉ rõ cổng trao đổi công khai giữa chúng. Đồng thời nêu lộ trình chuẩn hóa dần từ Nấc 0 lên Nấc 3 để tránh làm nghẽn giai đoạn khám phá.

---

## Chương 5. Bốn hồ sơ thực tế và năm tình huống thực hành

### Bốn hồ sơ hệ thống chiếu qua Khung Kiến trúc Miền Tứ Tầng

#### Hồ sơ 1, Hệ thống sổ cái công việc tối giản hai bảng

Một tổ chức chạy song song hàng chục đầu việc và nhiều phiên trợ lý tự động cùng lúc. Họ cần một sổ cái duy nhất để biết việc nào đang làm, việc nào bị tắc và ngăn các tác nhân tạo trùng mã nhiệm vụ.

Đội thiết kế chọn hướng đi tối giản. Ở tầng Tri thức ngữ nghĩa, họ đặt ra quy chuẩn "Bài kiểm tra ba giây": tiêu đề và mô tả ngắn phải đủ rõ để người quản lý đọc một tin nhắn nhắc việc là hiểu ngay tình huống. Ở tầng Hệ khái niệm chuẩn, họ giữ đúng một cây phân cấp sáu tầng *(từ Dòng sản phẩm xuống Nhiệm vụ con)* và tám trạng thái vòng đời. Phần Đồ thị tri thức giữ nhẹ bằng mối nối cha con và danh sách phụ thuộc.

Điểm sáng nhất nằm ở tầng Thiết kế hướng miền. Toàn bộ phần lõi chỉ gồm đúng **hai bảng dữ liệu được mã hóa**. Bảng *Hạng mục công việc* đóng vai trò Cụm dữ liệu nhất quán duy nhất. Bảng *Sự kiện kiểm toán* chỉ cho ghi nối tiếp. Trước khi ghi, hệ thống chạy **28 mã lỗi chặn cứng** theo nguyên tắc thế giới đóng như chặn trùng mã, chặn vòng lặp phụ thuộc và chặn vượt quá một cấp nhiệm vụ con.

Chính sự tối giản đó lại để lộ một cú vấp đáng nhớ. Vì ngại mở thêm bảng, nhóm phát triển gom nhiều trường ngữ cảnh quan trọng *(tóm tắt cho người duyệt, danh sách phiên hội thoại, khóa chống trùng lặp)* vào chung một cột dữ liệu mở. Khi một cầu nối bên ngoài cập nhật trạng thái công việc, nó vô tình ghi đè xóa trắng phần ngữ cảnh duyệt. Đội ngũ buộc phải vá lại bằng danh sách khóa cấm ghi đè *(một Lớp chống hỏng)* và thêm cổng kiểm tra đủ bốn tín hiệu ngữ cảnh cho đầu việc chờ duyệt. Tài liệu đặc tả ban đầu vẫn ghi năm trạng thái trong khi mã nguồn chạy thật đã lên tám trạng thái, minh chứng trực diện cho Luật số 11.

#### Hồ sơ 2, Hệ thống tri thức sản phẩm hai mặt

Một đội ngũ quản trị sản phẩm cần không gian vừa viết tài liệu khám phá và chiến lược dễ đọc như Bách khoa toàn thư cho con người, vừa giữ chuỗi truy vết nhân quả chặt chẽ *(từ Mục tiêu kinh doanh, Cơ hội, Giải pháp đến Tính năng)* để máy kiểm tra logic.

Họ triển khai **Kiến trúc hai mặt** khá bài bản. Mặt văn xuôi gắn sáu nhãn nhận thức *(Dữ liệu thực chứng, Thấu hiểu, Diễn giải, Giả thuyết, Câu hỏi mở, Quyết định)* cùng kho lưu mười loại nguồn thô. Mặt đồ thị dựng mạng lưới nhân quả lớn gồm gần chín mươi loại thực thể và hơn sáu mươi loại quan hệ. Nó tự động chiếu lên hơn mười khung phân tích chiến lược và biên dịch tài liệu yêu cầu sản phẩm không tốn chi phí mô hình ngôn ngữ. Ở tầng hành vi, hệ thống dựng **Đồ thị ảo trong bộ nhớ**, chạy **14 luật kiểm định tất định**, đặt giao diện web chỉ-đọc cho người duyệt và chặn tác nhân tự ký duyệt.

Hai cú vấp của dự án này minh họa rõ bài học của Chương 1 và Chương 2. Ở phiên bản đầu, nhóm siết quá chặt khi ép mọi ý tưởng nháp của tác nhân đi qua quy trình Đề xuất thay đổi nghiêm ngặt. Tốc độ khám phá lập tức bị tắc. Sang phiên bản sau, họ chuyển sang **Chuẩn hóa dần theo độ chín**, mở cửa ghi nhanh vào vùng *Nháp của tác nhân* và chỉ chạy chốt chặt khi thăng cấp lên chuẩn. Cú vấp còn lại là việc gom quy tắc trình bày tài liệu, từ điển khung tư duy và đồ thị dự án vào chung một trục "Hệ khái niệm". Kiến trúc phình thành **hai cơ sở dữ liệu với tổng 45 bảng**, làm tài liệu cũ *(ghi 55 thực thể và 12 luật)* lệch hẳn so với mã nguồn đang chạy *(87 thực thể và 14 luật)*.

#### Hồ sơ 3, Hệ thống bản đồ kiểm toán năng lực tác nhân không nhân bản

Khi số lượng kỹ năng và tác nhân phần mềm trong một tổ chức tăng lên hàng chục gói lưu trên kho mã nguồn, cách làm cũ là chép nội dung tệp đặc tả vào cơ sở dữ liệu để kiểm toán nhanh chóng vỡ trận. Chỉ sau vài ngày sửa mã, hai bản lệch nhau hoàn toàn.

Đội kỹ thuật chuyển sang mẫu **Tệp đĩa là nguồn gốc, đồ thị là lớp phủ**. Kho mã nguồn trên đĩa giữ nguyên văn bản gốc cùng bộ hơn một trăm thẻ giải thích tiếng Việt phổ thông. Cơ sở dữ liệu đồ thị không sao chép nội dung. Nó chỉ giữ một khung từ điển chuẩn gần ba trăm nút và hơn bảy trăm cạnh ở chế độ chỉ-đọc, nối sang các mảnh năng lực trên đĩa qua **mã băm kiểm tra toàn vẹn** *(SHA-256)*. Mỗi khi tệp trên đĩa đổi, hệ thống phát hiện đúng mảnh thay đổi để đánh dấu cần rà lại mà vẫn giữ nguyên nhận xét đánh giá cũ.

Một điểm hay ở hệ thống này là **Động cơ hướng dẫn cảnh báo sớm không chặn**. Ngay lúc tác nhân viết nháp, công cụ chỉ ra các lỗi mỏng ý hoặc thiếu bằng chứng để tự sửa trước khi gửi duyệt. Tầng lõi cũng tách biệt Người đề xuất với Người phê duyệt bằng bộ lọc định danh. Hạn chế còn lại là việc đặt chung mười tám nhóm thực thể khác bản chất *(từ nguyên lý, trích dẫn học thuật đến cấu kiện kỹ thuật)* vào duy nhất một bảng nút, làm mờ ranh giới giữa từ điển tham chiếu và ngữ cảnh thực thi.

#### Hồ sơ 4, Nền tảng soạn thảo tri thức cộng tác tách bạch khai báo với kiểm chứng

Ở quy mô từ năm đến năm trăm kỹ sư, bài toán khó nhất là giữ tài liệu kiến trúc không biến thành kho tài liệu chết.

Nền tảng này giải bài toán bằng ba quyết định kiến trúc dứt khoát. Trước hết, họ tách thành hai hệ thống riêng nối qua bốn cổng công khai có phiên bản. Một bên chỉ quản **Đồ thị tài liệu và Khai báo của con người** với bộ từ vựng đóng tối giản gồm **16 loại đối tượng và 17 loại quan hệ**. Bên kia giữ **Đồ thị ngữ cảnh và quyền kết luận độ lệch** từ tín hiệu hạ tầng thật. Về quy trình, họ triển khai Chuẩn hóa dần rất mượt: nhóm cùng viết tự do, đánh dấu khai báo tạm, thăng cấp thành đối tượng bất biến chỉ để lại Con trỏ tham chiếu, rồi dùng **So sánh khác biệt theo ngữ nghĩa** để bỏ qua những lần chỉnh câu chữ thông thường. Quan trọng nhất là tính trung thực giữa *Đã khai báo*, *Đã liên kết* và *Đã kiểm chứng*. Khi công cụ hỏi đáp không thấy thông tin trong kho khai báo, nó trả lời thẳng "Chưa có câu trả lời được khai báo, không suy đoán" và coi "Chưa biết" là một phát hiện hợp lệ.

Bài học lớn nhất từ Hồ sơ 4 rất sáng rõ. Quy mô doanh nghiệp không đồng nghĩa với việc phình hệ khái niệm lên cả trăm loại phức tạp. Bộ từ vựng đóng tối giản nhưng sắc bén, đặt trong ranh giới Ngữ cảnh tách biệt chặt và trung thực về ba mức tin cậy, mới giúp hệ thống sống lâu.

---

### Năm tình huống thực hành và cách giải quyết

#### Tình huống 1, Nhầm lẫn giữa thế giới mở và thế giới đóng trong trợ lý hợp đồng
Một công ty xây trợ lý tư vấn hợp đồng cho doanh nghiệp vừa và nhỏ. Trong đồ thị dữ liệu, hợp đồng mẫu số 108 chưa có dòng nào nói về điều khoản "phạt vi phạm bảo mật". Khi nhân viên hỏi hợp đồng có điều khoản này không, trợ lý đáp chắc nịch: "Không có điều khoản phạt bảo mật, anh chị có thể ký ngay." Hai tuần sau, công ty bị phạt vì điều khoản đó nằm trong phụ lục dạng ảnh quét chưa nạp vào hệ thống.

Đội ngũ đã mang **Nguyên tắc thế giới đóng** áp nhầm vào kho tri thức chưa hoàn chỉnh *(vi phạm Luật số 5)* và đánh đồng việc chưa nạp dữ liệu với đã kiểm chứng thực tế *(vi phạm Luật số 6)*. Cách sửa là tách hai luồng hành xử:
- Luồng tra cứu nội dung hợp đồng chạy theo **Nguyên tắc thế giới mở**. Câu trả lời chuẩn là "Chưa tìm thấy khai báo về điều khoản phạt bảo mật trong các phần đã nạp, trạng thái hiện tại là Chưa biết."
- Luồng xác nhận "Đủ điều kiện ký" chạy theo **Nguyên tắc thế giới đóng**. Hệ thống chỉ cho phép kết luận khi mọi phụ lục đã qua bước kiểm chứng thực tế và có chữ ký duyệt của pháp chế *(Luật số 10)*.

#### Tình huống 2, Lỗi trộn bảng trong phần mềm tuyển dụng
Một kỹ sư thiết kế cơ sở dữ liệu tuyển dụng với năm bảng ngang hàng gồm *Ứng viên mới*, *Ứng viên đang phỏng vấn*, *Ứng viên trúng tuyển*, *Người phỏng vấn* và *Nhân viên chính thức*. Chạy hai tháng, hệ thống rối tung vì một nhân viên chính thức ứng tuyển nội bộ sang phòng khác xuất hiện ở ba bảng cùng lúc và mất lịch sử đánh giá khi chuyển bảng.

Lỗi gốc là trộn Bản chất gốc, Trạng thái vòng đời và Vai trò vào chung cấp bảng thực thể *(vi phạm Luật số 4)*. Cấu trúc đúng theo khung gUFO chỉ cần:
- **Bản chất gốc:** *Con người* và *Hồ sơ ứng tuyển* *(nối một Con người với một Vị trí cần tuyển)*.
- **Vai trò trong quan hệ:** *Ứng viên*, *Người phỏng vấn* và *Nhân viên chính thức* là vai trò theo từng quan hệ. Một người có thể vừa phỏng vấn vị trí này vừa ứng tuyển nội bộ vị trí khác mà không nhân đôi hồ sơ.
- **Trạng thái vòng đời:** *Mới nộp*, *Đang phỏng vấn*, *Trúng tuyển*, *Từ chối* đặt thành máy trạng thái ngay trên *Hồ sơ ứng tuyển*.
- **Sự kiện đã xảy ra:** *Chấm điểm phỏng vấn* và *Chuyển giai đoạn* lưu nối tiếp trong nhật ký sự kiện *(Luật số 9)*.

#### Tình huống 3, Thiết kế lại công cụ cho tác nhân chăm sóc khách hàng
Một chuỗi bán lẻ định nối trợ lý chăm sóc khách hàng qua Giao thức Ngữ cảnh Mô hình bằng một máy chủ duy nhất có hai hàm *Chạy truy vấn tùy ý* và *Cập nhật bảng bất kỳ*. Máy chủ trỏ thẳng vào cơ sở dữ liệu sản xuất chứa chung Đơn hàng, Kho vận và Công nợ tài chính.

Thiết kế này xóa sạch ranh giới Ngữ cảnh tách biệt, vi phạm Luật số 8 *(phơi quyền ghi thô thiếu Điều kiện từ chối)* và Luật số 10 *(bỏ trống cổng người duyệt ở thao tác tài chính)*. Kiến trúc an toàn cần tách thành ba máy chủ công cụ riêng cho *Đơn hàng*, *Giao vận* và *Hoàn tiền tài chính*. Trợ lý chăm sóc khách hàng chỉ có quyền đọc hẹp và gọi Lệnh theo ý định như *Tạo đề xuất hoàn tiền*. Lệnh này chặn ngay nếu quá hạn 14 ngày hoặc đã có yêu cầu hoàn tiền đang mở, chạy kiểm định đầu ra và đặt cổng người duyệt cho khoản vượt hạn mức.

#### Tình huống 4, Cứu nhóm khởi nghiệp ba người khỏi bệnh hệ khái niệm bỏ xó
Một nhóm khởi nghiệp giáo dục ba người dành trọn bốn tuần đầu dựng hệ khái niệm chín mươi loại thực thể, bốn tầng duyệt và hai cơ sở dữ liệu cho kho bài giảng. Sang tuần thứ năm, hai giáo viên cộng tác bỏ cuộc quay lại viết tài liệu rời.

Nhóm đã mặc áo doanh nghiệp lớn cho đội ba người *(vi phạm Luật số 1)* và ép hình thức hóa Nấc 3 ngay ngày đầu *(bỏ qua Luật số 12)*. Cách làm lại trong một tuần theo bài học của Shipman và Marshall *(1999)* là rút hệ khái niệm về đúng **sáu loại cốt lõi** *(Môn học, Chủ đề, Bài giảng, Câu hỏi, Khái niệm kiến thức, Phiên bản phát hành)* trên một kho dữ liệu duy nhất. Giáo viên viết tự do bằng văn bản bình thường ở **Nấc 0**, gắn vài thẻ khái niệm nhẹ có cảnh báo sớm không chặn ở **Nấc 1**. Hệ thống chỉ chạy kiểm định cấu trúc kèm một lượt trưởng nhóm duyệt ở **Nấc 3** ngay trước lúc xuất bản cho học sinh.

#### Tình huống 5, Sửa lỗi trợ lý báo nhầm chương trình khuyến mãi hết hạn
Trở lại ví dụ mở đầu Chương 3: trợ lý bán hàng vẫn báo giảm ba mươi phần trăm cho gói cao cấp dù chương trình hết hạn từ tháng trước vì tài liệu cũ và mới nằm chung trong kho tìm kiếm.

Giải pháp theo Đồ thị có dấu mốc thời gian hai chiều *(Rasmussen và cộng sự, 2025)* không xóa tài liệu khuyến mãi cũ vì kế toán và chăm sóc khách hàng vẫn cần đối chiếu hợp đồng ký tháng trước *(Luật số 9)*. Thay vào đó, hệ thống gắn dấu mốc hiệu lực *(từ ngày đến ngày)*, chuyển bản cũ sang trạng thái **Bị thay thế** và nối cạnh chỉ rõ chương trình mới thay thế nó. Trong từ điển chung, tách rõ *Chính sách hiện hành* với *Chính sách lịch sử bị thay thế* *(Luật số 2)*. Tại cửa truy xuất của trợ lý, đặt bộ lọc tất định mặc định chỉ lấy nút còn hiệu lực theo đồng hồ hệ thống, chỉ mở tìm dữ liệu cũ khi khách hỏi rõ một mốc thời gian quá khứ.

---

*Câu hỏi mở để bạn áp dụng ngay ngày mai:* Nếu đặt hệ thống phần mềm hoặc trợ lý trí tuệ nhân tạo bạn đang làm lên bàn kiểm định mười hai luật ở Chương 4, đâu là hai luật hệ thống đang hở sườn nặng nhất, và bạn cần bao nhiêu giờ để vá chúng trước khi thêm tính năng mới?

---

## Tài liệu tham khảo

1. Almeida, J. P. A., Guizzardi, G., Sales, T. P., và Fonseca, C. M. (2026). *gUFO: A Gentle Foundational Ontology for Semantic Web Knowledge Graphs*. Bản tiền ấn phẩm `arXiv:2603.20948`.
2. Brandolini, A. *Introducing EventStorming: An act of deliberate collective learning*. Leanpub.
3. Braun, V., và Clarke, V. (2006). *Using thematic analysis in psychology*. Qualitative Research in Psychology, 3(2), 77–101.
4. DeMarco, T. (1979). *Structured Analysis and System Specification*. Prentice Hall.
5. Edge, D., Trinh, H., Cheng, N., Bradley, J., Chao, A., Mody, A., Truitt, S., Metropolitansky, D., Ness, R. O., và Larson, J. (2024). *From Local to Global: A GraphRAG Approach to Query-Focused Summarization*. Viện Nghiên cứu Microsoft, bản tiền ấn phẩm `arXiv:2404.16130`.
6. Evans, E. (2003). *Domain-Driven Design: Tackling Complexity in the Heart of Software*. Addison-Wesley.
7. Garcez, A. d'Avila, và Lamb, L. C. (2023). *Neurosymbolic AI: The 3rd Wave*. Artificial Intelligence Review.
8. Gruber, T. R. (1993). *A Translation Approach to Portable Ontology Specifications*. Knowledge Acquisition, 5(2), 199–220.
9. Guo, Z., Xia, L., Yu, Y., Ao, T., và Huang, C. (2024). *LightRAG: Simple and Fast Retrieval-Augmented Generation*. Đại học Hồng Kông, bản tiền ấn phẩm `arXiv:2410.05779`.
10. Hogan, A., Blomqvist, E., Cochez, M., d'Amato, C., de Melo, G., Gutierrez, C., Labra Gayo, J. E., Kirrane, S., Neumaier, S., Polleres, A., Navigli, R., Ngonga Ngomo, A.-C., Rashid, S. M., Rula, A., Schmelzeisen, L., Sequeda, J., Staab, S., và Zimmermann, A. (2021). *Knowledge Graphs*. ACM Computing Surveys, bản tiền ấn phẩm `arXiv:2003.02320`.
11. Jacobson, I. (1992). *Object-Oriented Software Engineering: A Use Case Driven Approach*. Addison-Wesley.
12. Mohsenimofidi, S., Galster, M., Treude, C., và Baltes, S. (2025). *Context Engineering for AI Agents in Open-Source Software*. Trình bày tại Hội nghị *Mining Software Repositories (MSR 2026)*, bản tiền ấn phẩm `arXiv:2510.21413`.
13. Nonaka, I., và Takeuchi, H. (1995). *The Knowledge-Creating Company: How Japanese Companies Create the Dynamics of Innovation*. Oxford University Press.
14. Peng, B., Zhu, Y., Liu, Y., Bo, X., Shi, H., Hong, C., Zhang, Y., và Tang, S. (2024). *Graph Retrieval-Augmented Generation: A Survey*. Bản tiền ấn phẩm `arXiv:2408.08921`.
15. Rasmussen, P., Paliychuk, P., Beauvais, T., Ryan, J., và Chalef, D. (2025). *Zep: A Temporal Knowledge Graph Architecture for Agent Memory*. Bản tiền ấn phẩm `arXiv:2501.13956`.
16. Sharma, A., Cochrane, K., và Wallace, J. R. (2025). *DeTAILS: Deep Thematic Analysis with Iterative LLM Support*. Đại học Waterloo, bản tiền ấn phẩm `arXiv:2510.17575`.
17. Shipman, F. M., và Marshall, C. C. (1999). *Formality Considered Harmful: Experiences, Emerging Themes, and Directions on the Use of Formal Representations in Interactive Systems*. Computer Supported Cooperative Work, 8(4), 333–352.
18. Tổ chức Chuẩn mực Web Toàn cầu (2012). *OWL 2 Web Ontology Language Primer (Second Edition)*. Khuyến nghị chuẩn chính thức, ngày 11 tháng 12 năm 2012.
19. Tổ chức Chuẩn mực Web Toàn cầu (2017). *Shapes Constraint Language (SHACL)*. Khuyến nghị chuẩn chính thức, ngày 20 tháng 7 năm 2017.
20. Tuan, T. L., và Sanyal, A. (2026). *Ontology-Constrained Neural Reasoning in Enterprise Agentic Systems: A Neurosymbolic Architecture for Domain-Grounded AI Agents*. Bản tiền ấn phẩm `arXiv:2604.00555`.
21. Vernon, V. (2013). *Implementing Domain-Driven Design*. Addison-Wesley.
22. Vijay, D., và Ethiraj, V. (2025). *Graph-Symbolic Policy Enforcement and Control (G-SPEC): A Neuro-Symbolic Framework for Safe Agentic AI in 5G Autonomous Networks*. Bản tiền ấn phẩm `arXiv:2512.20275`.
23. Winograd, T., và Flores, F. (1986). *Understanding Computers and Cognition: A New Foundation for Design*. Ablex Publishing.
24. Yourdon, E. (1989). *Modern Structured Analysis*. Prentice Hall.
