<?php
/**
 * CÀI ĐẶT: chữ và link hay phải đổi nằm hết ở đây.
 * Sửa chữ nằm trong dấu nháy, giữ nguyên dấu nháy, dấu phẩy và dấu =>.
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

return array(

	// Chữ trên banner trang chủ. Ảnh nền vẫn là ảnh slider đang có.
	'banner' => array(
		'tieu_de'     => 'Đèn LED nhà xưởng từ 30W đến 300W',
		'mo_ta'       => 'Philips, Rạng Đông, Điện Quang và các dòng BUFO, B-series. Gửi kích thước xưởng để nhận báo giá.',
		'nut_1'       => array( 'Nhận báo giá', '/lien-he/' ),
		'nut_2'       => array( 'Xem sản phẩm', '/san-pham/' ),
		'den_noi_bat' => 'bufo4-100', // Phần cuối đường link của sản phẩm.
		'ten_den'     => 'BUFO4-100',
	),

	// Dải cam kết: biểu tượng (ban-ve, hop, doi, xe), dòng đậm, dòng nhỏ.
	'cam_ket' => array(
		array( 'ban-ve', 'Tính bố trí đèn miễn phí', 'Mô phỏng bằng DIALux' ),
		array( 'hop', 'Hàng mẫu cho dự án', 'Tối đa 2 sản phẩm, có hoàn lại' ),
		array( 'doi', 'Lỗi đổi mới trong 15 ngày', 'Còn nguyên tem nhãn' ),
		array( 'xe', 'Giao hàng toàn quốc', 'Vận chuyển từ kho Hà Nội' ),
	),

	// Tên hãng cạnh tiêu đề từng công suất. Bên trái là phần đầu đường link danh mục hãng.
	'hang' => array(
		'cao-cap'    => 'HLB',
		'rang-dong'  => 'Rạng Đông',
		'philips'    => 'Philips',
		'dien-quang' => 'Điện Quang',
	),

	// Dự án trang chủ: phần cuối đường link bài dự án, tên hiện ra, dòng nhỏ.
	'du_an' => array(
		array( 'du-an-den-led-nha-xuong-100w-cong-ty-laird', 'Nhà xưởng Laird Việt Nam', 'Đèn LED nhà xưởng 100W' ),
		array( 'du-an-den-chieu-sang-nha-xuong-150w-cong-ty-nitori-furniture', 'Nhà xưởng Nitori Furniture', 'Đèn LED nhà xưởng 150W' ),
		array( 'den-led-chieu-sang-nha-xuong-100w', 'Nhà máy dược Merap', 'Đèn LED chống cháy nổ 100W' ),
		array( 'du-an-den-led-nha-xuong-150w-cong-ty-inoac', 'Nhà xưởng INOAC', 'Đèn LED nhà xưởng 150W' ),
	),

	// Thanh liên hệ ở đáy màn hình điện thoại.
	'lien_he' => array(
		'goi'     => '0967569588',
		'zalo'    => '0967569588',
		'bao_gia' => '/lien-he/',
	),
);
