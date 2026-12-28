(function () {
	'use strict';
	var d = document;

	// Zalo: chỉ thu nhỏ khi đang là nút tròn, khung chat mở ra giữ nguyên cỡ
	var zalo = d.querySelector('.zalo-chat-widget');
	if (zalo && window.ResizeObserver) {
		new ResizeObserver(function () {
			zalo.classList.toggle('hlb-nho', zalo.offsetWidth > 0 && zalo.offsetWidth <= 120);
		}).observe(zalo);
	}

	// Sidebar máy tính: tích ô là lọc ngay
	d.querySelectorAll('.hlb-may-tinh').forEach(function (f) {
		f.addEventListener('change', function () { f.submit(); });
	});

	var thanh = d.querySelector('.hlb-thanh');
	if (!thanh) { return; }

	// Đưa công suất đang xem vào giữa hàng
	var hang = thanh.querySelector('.hlb-hang-cong-suat'), dang = hang.querySelector('.hlb-dang-xem');
	if (dang) { hang.scrollLeft = dang.offsetLeft - hang.offsetLeft - (hang.clientWidth - dang.offsetWidth) / 2; }

	// Thu gọn đoạn giới thiệu trên điện thoại
	var gt = thanh.nextElementSibling, chu = gt && gt.querySelector('.term-description');
	if (chu && window.matchMedia('(max-width: 767px)').matches && chu.scrollHeight > 130) {
		var nut = d.createElement('button');
		nut.type = 'button';
		nut.className = 'hlb-xem-them';
		var dat = function (gon) {
			gt.classList.toggle('hlb-gon', gon);
			gt.classList.toggle('hlb-day-du', !gon);
			nut.textContent = gon ? 'Xem thêm' : 'Thu gọn';
			nut.setAttribute('aria-expanded', String(!gon));
		};
		dat(true);
		nut.addEventListener('click', function () { dat(!gt.classList.contains('hlb-gon')); });
		gt.appendChild(nut);
	}

	// Khung lọc
	var khung = d.querySelector('.hlb-khung'), mo = thanh.querySelector('.hlb-nut-loc');
	if (!khung || !mo) { return; }
	var form = khung.querySelector('form'), gui = form.querySelector('button[type=submit]'), sp = JSON.parse(khung.dataset.sanPham);
	var dem = function () {
		var chon = {};
		form.querySelectorAll('input:checked').forEach(function (o) {
			var k = o.name.slice(4, -2);
			(chon[k] = chon[k] || []).push(o.value);
		});
		var n = sp.filter(function (s) {
			return Object.keys(chon).every(function (k) {
				return chon[k].some(function (v) { return s[k].indexOf(v) > -1; });
			});
		}).length;
		gui.disabled = !n;
		gui.textContent = n ? 'Xem ' + n + ' sản phẩm' : 'Không có sản phẩm phù hợp';
	};
	var bat = function (m) {
		khung.hidden = !m;
		d.body.classList.toggle('hlb-dang-loc', m);
		(m ? khung.querySelector('.hlb-dong') : mo).focus();
	};
	// Trong khung, lựa chọn mờ có thể thành hợp lệ khi khách bỏ tích nhóm khác, nên mở lại hết
	form.querySelectorAll('input[disabled]').forEach(function (o) {
		o.disabled = false;
		o.parentNode.classList.remove('hlb-het');
	});
	form.addEventListener('change', dem);
	mo.addEventListener('click', function () { dem(); bat(true); });
	khung.querySelector('.hlb-dong').addEventListener('click', function () { bat(false); });
	khung.querySelector('.hlb-nen').addEventListener('click', function () { bat(false); });
	d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !khung.hidden) { bat(false); } });
})();
