<?php
/**
 * CÀI ĐẶT: những thứ hay phải đổi nằm hết ở đây.
 * Sửa chữ nằm trong dấu nháy, giữ nguyên dấu nháy, dấu phẩy và dấu =>.
 */
if ( ! defined( 'ABSPATH' ) ) {
	exit;
}

return array(

	// Khoảng giá. Mỗi dòng: 'mã trên link' => array( 'Tên hiện ra', giá từ, giá đến ).
	// "Giá đến" không tính vào khoảng: đèn đúng 2.000.000 nằm ở "2 - 3 triệu".
	'gia' => array(
		'0-1' => array( 'Dưới 1 triệu', 1, 1000000 ),
		'1-2' => array( '1 - 2 triệu', 1000000, 2000000 ),
		'2-3' => array( '2 - 3 triệu', 2000000, 3000000 ),
		'3-5' => array( '3 - 5 triệu', 3000000, 5000000 ),
		'5-0' => array( 'Trên 5 triệu', 5000000, 999999999 ),
	),

	// Tên hãng trong sidebar, xếp theo đúng thứ tự muốn hiện.
	// Bên trái là phần đầu đường link của danh mục hãng, ví dụ "rang-dong" trong "rang-dong-100w".
	'hang' => array(
		'cao-cap'    => 'HLB (BUFO, B-series)',
		'rang-dong'  => 'Rạng Đông',
		'philips'    => 'Philips',
		'dien-quang' => 'Điện Quang',
	),

	// Tiêu đề từng khối trong sidebar.
	'tieu_de' => array(
		'cong_suat' => 'Công suất',
		'hang'      => 'Hãng',
		'gia'       => 'Khoảng giá',
		'ip'        => 'Cấp bảo vệ',
		'goc'       => 'Góc chiếu',
	),

	// Tên lựa chọn sắp xếp đang hiện là "Test" trên website.
	'ten_pho_bien' => 'Phổ biến nhất',

	// Đường dẫn (slug) của menu trong sidebar sẽ được thay bằng khối mới.
	'menu' => 'danh-muc-san-pham',
);
