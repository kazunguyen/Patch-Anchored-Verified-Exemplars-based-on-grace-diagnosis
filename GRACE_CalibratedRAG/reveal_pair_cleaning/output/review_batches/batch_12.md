# ReVeal Stage 1 Candidates — Batch 12/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_8985_14916
- **IDs**: `reveal:train:8985` -> `reveal:train:14916` | **func**: `rfc2231_parse` | **project**: `debian` | **sim**: 0.9986 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (boundary_condition)
```diff
--- reveal:train:8985
+++ reveal:train:14916
@@ -12,11 +12,11 @@
  t_array_init ( & result , 8 ) ;
  t_array_init ( & rfc2231_params_arr , 8 ) ;
  while ( ( ret = rfc822_parse_content_param ( ctx , & key , & value ) ) != 0 ) {
  if ( ret < 0 ) {
  broken = TRUE ;
- if ( ctx -> data == ctx -> end ) break ;
+ if ( ctx -> data >= ctx -> end ) break ;
  ctx -> data ++ ;
  continue ;
  }
  p = strchr ( key , '*' ) ;
  if ( p != NULL ) {
```

## reveal_clean_8991_16389
- **IDs**: `reveal:train:8991` -> `reveal:train:16389` | **func**: `txd_decode_frame` | **project**: `debian` | **sim**: 0.9611 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:8991
+++ reveal:train:16389
@@ -1,10 +1,8 @@
 static int txd_decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
- TXDContext * const s = avctx -> priv_data ;
  GetByteContext gb ;
- AVFrame * picture = data ;
- AVFrame * const p = & s -> picture ;
+ AVFrame * const p = data ;
  unsigned int version , w , h , d3d_format , depth , stride , flags ;
  unsigned int y , v ;
  uint8_t * ptr ;
  uint32_t * pal ;
  int ret ;
@@ -29,14 +27,13 @@
  }
  else {
  av_log ( avctx , AV_LOG_ERROR , "depth of %i is unsupported\n" , depth ) ;
  return AVERROR_PATCHWELCOME ;
  }
- if ( p -> data [ 0 ] ) avctx -> release_buffer ( avctx , p ) ;
  if ( ( ret = av_image_check_size ( w , h , 0 , avctx ) ) < 0 ) return ret ;
  if ( w != avctx -> width || h != avctx -> height ) avcodec_set_dimensions ( avctx , w , h ) ;
- if ( ( ret = ff_get_buffer ( avctx , p ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( avctx , p , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  p -> pict_type = AV_PICTURE_TYPE_I ;
  ptr = p -> data [ 0 ] ;
@@ -78,11 +75,10 @@
  }
  break ;
  default : goto unsupported ;
  }
  }
- * picture = s -> picture ;
  * got_frame = 1 ;
  return avpkt -> size ;
  unsupported : av_log ( avctx , AV_LOG_ERROR , "unsupported d3d format (%08x)\n" , d3d_format ) ;
  return AVERROR_PATCHWELCOME ;
  }
```

## reveal_clean_9060_5507
- **IDs**: `reveal:train:9060` -> `reveal:train:5507` | **func**: `unupack` | **project**: `debian` | **sim**: 0.9883 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:9060
+++ reveal:train:5507
@@ -99,14 +99,20 @@
  ( unsigned int ) j < count ;
  j ++ , loc_edi += 4 ) cli_writeint32 ( loc_edi , 0x400 ) ;
  loc_edi = dest + cli_readint32 ( loc_esi + 0xc ) - vma ;
  if ( upack_version == UPACK_0297729 ) loc_edi = dest + vma - base ;
  pushed_esi = loc_edi ;
- end_edi = dest + cli_readint32 ( loc_esi + 0x34 ) - vma ;
  if ( upack_version == UPACK_0297729 ) {
  end_edi = dest + cli_readint32 ( loc_esi + 0x64 ) - vma ;
  save3 = cli_readint32 ( loc_esi + 0x40 ) ;
+ }
+ else {
+ end_edi = dest + cli_readint32 ( loc_esi + 0x34 ) - vma ;
+ }
+ if ( loc_edi > end_edi ) {
+ cli_debug ( "Upack: loc_edi > end_edi breaks cli_rebuildpe() bb#11216\n" ) ;
+ return - 1 ;
  }
  cli_dbgmsg ( "Upack: data initialized, before upack lzma call!\n" ) ;
  if ( ( ret = ( uint32_t ) unupack399 ( dest , dsize , 0 , loc_ebx , 0 , loc_edi , end_edi , shlsize , paddr ) ) == 0xffffffff ) return - 1 ;
  }
  else {
@@ -228,10 +234,14 @@
  loc_ecx = 0 ;
  loc_esi += 4 ;
  end_edi = dest + cli_readint32 ( loc_esi - 0x28 ) - base ;
  loc_esi = save_edi ;
  }
+ if ( loc_edi > end_edi ) {
+ cli_debug ( "Upack(alt begin): loc_edi > end_edi breaks cli_rebuildpe() bb#11216\n" ) ;
+ return - 1 ;
+ }
  cli_dbgmsg ( "Upack: data initialized, before upack lzma call!\n" ) ;
  if ( ( ret = ( uint32_t ) unupack399 ( dest , dsize , loc_ecx , loc_ebx , loc_ecx , loc_edi , end_edi , shlsize , paddr ) ) == 0xffffffff ) return - 1 ;
  if ( upack_version == UPACK_399 ) save3 = cli_readint32 ( loc_esi + 0x40 ) ;
  else if ( upack_version == UPACK_11_12 ) save3 = cli_readint32 ( dest + vma + ep + 0x174 ) ;
  }
```

## reveal_clean_9061_16324
- **IDs**: `reveal:train:9061` -> `reveal:train:16324` | **func**: `v410_decode_frame` | **project**: `debian` | **sim**: 0.9355 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:9061
+++ reveal:train:16324
@@ -1,18 +1,16 @@
 static int v410_decode_frame ( AVCodecContext * avctx , void * data , int * got_frame , AVPacket * avpkt ) {
- AVFrame * pic = avctx -> coded_frame ;
+ AVFrame * pic = data ;
  uint8_t * src = avpkt -> data ;
  uint16_t * y , * u , * v ;
  uint32_t val ;
  int i , j ;
- if ( pic -> data [ 0 ] ) avctx -> release_buffer ( avctx , pic ) ;
  if ( avpkt -> size < 4 * avctx -> height * avctx -> width ) {
  av_log ( avctx , AV_LOG_ERROR , "Insufficient input data.\n" ) ;
  return AVERROR ( EINVAL ) ;
  }
- pic -> reference = 0 ;
- if ( ff_get_buffer ( avctx , pic ) < 0 ) {
+ if ( ff_get_buffer ( avctx , pic , 0 ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "Could not allocate buffer.\n" ) ;
  return AVERROR ( ENOMEM ) ;
  }
  pic -> key_frame = 1 ;
  pic -> pict_type = AV_PICTURE_TYPE_I ;
@@ -34,8 +32,7 @@
  y += pic -> linesize [ 0 ] >> 1 ;
  u += pic -> linesize [ 1 ] >> 1 ;
  v += pic -> linesize [ 2 ] >> 1 ;
  }
  * got_frame = 1 ;
- * ( AVFrame * ) data = * pic ;
  return avpkt -> size ;
  }
```

## reveal_clean_9073_13136
- **IDs**: `reveal:train:9073` -> `reveal:train:13136` | **func**: `ff_intrax8_decode_picture` | **project**: `debian` | **sim**: 0.9979 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:9073
+++ reveal:train:13136
@@ -37,11 +37,11 @@
  if ( x8_decode_intra_mb ( w , 2 ) ) goto error ;
  s -> dest [ 1 ] += 8 ;
  s -> dest [ 2 ] += 8 ;
  s -> mbskip_table [ mb_xy ] = 0 ;
  s -> mbintra_table [ mb_xy ] = 1 ;
- s -> current_picture . f . qscale_table [ mb_xy ] = w -> quant ;
+ s -> current_picture . qscale_table [ mb_xy ] = w -> quant ;
  mb_xy ++ ;
  }
  s -> dest [ 0 ] += 8 ;
  }
  if ( s -> mb_y & 1 ) {
```

## reveal_clean_9115_11719
- **IDs**: `reveal:train:9115` -> `reveal:train:11719` | **func**: `scalararraysel_containment` | **project**: `debian` | **sim**: 0.9908 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:9115
+++ reveal:train:11719
@@ -23,11 +23,11 @@
  ReleaseVariableStats ( vardata ) ;
  return - 1.0 ;
  }
  cmpfunc = & typentry -> cmp_proc_finfo ;
  if ( ! isEquality ) useOr = ! useOr ;
- if ( HeapTupleIsValid ( vardata . statsTuple ) ) {
+ if ( HeapTupleIsValid ( vardata . statsTuple ) && statistic_proc_security_check ( & vardata , cmpfunc -> fn_oid ) ) {
  Form_pg_statistic stats ;
  Datum * values ;
  int nvalues ;
  float4 * numbers ;
  int nnumbers ;
```

## reveal_clean_9124_17462
- **IDs**: `reveal:train:9124` -> `reveal:train:17462` | **func**: `apply_frame_size` | **project**: `debian` | **sim**: 0.9174 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:9124
+++ reveal:train:17462
@@ -1,7 +1,8 @@
 static void apply_frame_size ( VP9_COMMON * cm , int width , int height ) {
- if ( cm -> width != width || cm -> height != height ) {
+ # if CONFIG_SIZE_LIMIT if ( width > DECODE_WIDTH_LIMIT || height > DECODE_HEIGHT_LIMIT ) vpx_internal_error ( & cm -> error , VPX_CODEC_CORRUPT_FRAME , "Width and height beyond allowed size." ) ;
+ # endif if ( cm -> width != width || cm -> height != height ) {
  if ( width > cm -> width || height > cm -> height ) {
  if ( vp9_resize_frame_buffers ( cm , width , height ) ) vpx_internal_error ( & cm -> error , VPX_CODEC_MEM_ERROR , "Failed to allocate frame buffers" ) ;
  }
  cm -> width = width ;
  cm -> height = height ;
```

## reveal_clean_9132_15892
- **IDs**: `reveal:train:9132` -> `reveal:train:15892` | **func**: `cState_space_before_set` | **project**: `debian` | **sim**: 0.9815 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:9132
+++ reveal:train:15892
@@ -10,10 +10,10 @@
  state -> space_before_len = 0 ;
  }
  }
  else {
  if ( state -> space_before ) ruby_xfree ( state -> space_before ) ;
- state -> space_before = strdup ( RSTRING_PTR ( space_before ) ) ;
+ state -> space_before = fstrndup ( RSTRING_PTR ( space_before ) , len ) ;
  state -> space_before_len = len ;
  }
  return Qnil ;
  }
```

## reveal_clean_9134_17474
- **IDs**: `reveal:train:9134` -> `reveal:train:17474` | **func**: `jbig2_end_of_stripe` | **project**: `debian` | **sim**: 0.9794 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (integer_type)
```diff
--- reveal:train:9134
+++ reveal:train:17474
@@ -1,9 +1,9 @@
 int jbig2_end_of_stripe ( Jbig2Ctx * ctx , Jbig2Segment * segment , const uint8_t * segment_data ) {
  Jbig2Page page = ctx -> pages [ ctx -> current_page ] ;
- int end_row ;
- end_row = jbig2_get_int32 ( segment_data ) ;
+ uint32_t end_row ;
+ end_row = jbig2_get_uint32 ( segment_data ) ;
  if ( end_row < page . end_row ) {
  jbig2_error ( ctx , JBIG2_SEVERITY_WARNING , segment -> number , "end of stripe segment with non-positive end row advance" " (new end row %d vs current end row %d)" , end_row , page . end_row ) ;
  }
  else {
  jbig2_error ( ctx , JBIG2_SEVERITY_INFO , segment -> number , "end of stripe: advancing end row to %d" , end_row ) ;
```

## reveal_clean_9181_9297
- **IDs**: `reveal:train:9181` -> `reveal:train:9297` | **func**: `ar_parse_gnu_filename_table` | **project**: `debian` | **sim**: 0.994 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:9181
+++ reveal:train:9297
@@ -17,7 +17,7 @@
  ar -> strtab [ size - 1 ] = '\0' ;
  return ( ARCHIVE_OK ) ;
  bad_string_table : archive_set_error ( & a -> archive , EINVAL , "Invalid string table" ) ;
  free ( ar -> strtab ) ;
  ar -> strtab = NULL ;
- return ( ARCHIVE_WARN ) ;
+ return ( ARCHIVE_FATAL ) ;
  }
```

## reveal_clean_9185_6597
- **IDs**: `reveal:train:9185` -> `reveal:train:6597` | **func**: `cgroupfs_mount_cgroup` | **project**: `debian` | **sim**: 0.9981 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:9185
+++ reveal:train:6597
@@ -19,11 +19,11 @@
  return false ;
  }
  path = calloc ( 1 , bufsz ) ;
  if ( ! path ) return false ;
  snprintf ( path , bufsz , "%s/sys/fs/cgroup" , root ) ;
- r = mount ( "cgroup_root" , path , "tmpfs" , MS_NOSUID | MS_NODEV | MS_NOEXEC | MS_RELATIME , "size=10240k,mode=755" ) ;
+ r = safe_mount ( "cgroup_root" , path , "tmpfs" , MS_NOSUID | MS_NODEV | MS_NOEXEC | MS_RELATIME , "size=10240k,mode=755" , root ) ;
  if ( r < 0 ) {
  SYSERROR ( "could not mount tmpfs to /sys/fs/cgroup in the container" ) ;
  return false ;
  }
  for ( info = base_info ;
```

## reveal_clean_9260_483
- **IDs**: `reveal:train:9260` -> `reveal:train:483` | **func**: `vp9_set_speed_features` | **project**: `chrome` | **sim**: 0.9957 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:9260
+++ reveal:train:483
@@ -54,10 +54,11 @@
  sf -> allow_skip_recode = 0 ;
  sf -> lpf_pick = LPF_PICK_FROM_FULL_IMAGE ;
  sf -> use_fast_coef_updates = TWO_LOOP ;
  sf -> use_fast_coef_costing = 0 ;
  sf -> mode_skip_start = MAX_MODES ;
+ sf -> schedule_mode_search = 0 ;
  sf -> use_nonrd_pick_mode = 0 ;
  for ( i = 0 ;
  i < BLOCK_SIZES ;
  ++ i ) sf -> inter_mode_mask [ i ] = INTER_ALL ;
  sf -> max_intra_bsize = BLOCK_64X64 ;
```

## reveal_clean_9286_6500
- **IDs**: `reveal:train:9286` -> `reveal:train:6500` | **func**: `setup_buffer_inter` | **project**: `chrome` | **sim**: 0.9957 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:9286
+++ reveal:train:6500
@@ -1,10 +1,10 @@
 static void setup_buffer_inter ( VP9_COMP * cpi , MACROBLOCK * x , const TileInfo * const tile , MV_REFERENCE_FRAME ref_frame , BLOCK_SIZE block_size , int mi_row , int mi_col , int_mv frame_nearest_mv [ MAX_REF_FRAMES ] , int_mv frame_near_mv [ MAX_REF_FRAMES ] , struct buf_2d yv12_mb [ 4 ] [ MAX_MB_PLANE ] ) {
  const VP9_COMMON * cm = & cpi -> common ;
  const YV12_BUFFER_CONFIG * yv12 = get_ref_frame_buffer ( cpi , ref_frame ) ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
- MODE_INFO * const mi = xd -> mi [ 0 ] ;
+ MODE_INFO * const mi = xd -> mi [ 0 ] . src_mi ;
  int_mv * const candidates = mi -> mbmi . ref_mvs [ ref_frame ] ;
  const struct scale_factors * const sf = & cm -> frame_refs [ ref_frame - 1 ] . sf ;
  vp9_setup_pred_block ( xd , yv12_mb [ ref_frame ] , yv12 , mi_row , mi_col , sf , sf ) ;
  vp9_find_mv_refs ( cm , xd , tile , mi , ref_frame , candidates , mi_row , mi_col ) ;
  vp9_find_best_ref_mvs ( xd , cm -> allow_high_precision_mv , candidates , & frame_nearest_mv [ ref_frame ] , & frame_near_mv [ ref_frame ] ) ;
```

## reveal_clean_9302_39
- **IDs**: `reveal:train:9302` -> `reveal:train:39` | **func**: `ReadLABELImage` | **project**: `debian` | **sim**: 0.9957 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:9302
+++ reveal:train:39
@@ -82,11 +82,11 @@
  InheritException ( exception , & image -> exception ) ;
  image = DestroyImageList ( image ) ;
  return ( ( Image * ) NULL ) ;
  }
  ( void ) FormatLocaleString ( geometry , MaxTextExtent , "%+g%+g" , draw_info -> direction == RightToLeftDirection ? image -> columns - metrics . bounds . x2 : 0.0 , draw_info -> gravity == UndefinedGravity ? metrics . ascent : 0.0 ) ;
- draw_info -> geometry = AcquireString ( geometry ) ;
+ ( void ) CloneString ( & draw_info -> geometry , geometry ) ;
  status = AnnotateImage ( image , draw_info ) ;
  if ( image_info -> pointsize == 0.0 ) {
  char pointsize [ MaxTextExtent ] ;
  ( void ) FormatLocaleString ( pointsize , MaxTextExtent , "%.20g" , draw_info -> pointsize ) ;
  ( void ) SetImageProperty ( image , "label:pointsize" , pointsize ) ;
```

## reveal_clean_9305_8129
- **IDs**: `reveal:train:9305` -> `reveal:train:8129` | **func**: `render_slice` | **project**: `debian` | **sim**: 0.9962 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:9305
+++ reveal:train:8129
@@ -7,14 +7,14 @@
  int plane , first_pixel ;
  if ( slice >= s -> c_superblock_height ) return ;
  for ( plane = 0 ;
  plane < 3 ;
  plane ++ ) {
- uint8_t * output_plane = s -> current_frame . data [ plane ] + s -> data_offset [ plane ] ;
- uint8_t * last_plane = s -> last_frame . data [ plane ] + s -> data_offset [ plane ] ;
- uint8_t * golden_plane = s -> golden_frame . data [ plane ] + s -> data_offset [ plane ] ;
- int stride = s -> current_frame . linesize [ plane ] ;
+ uint8_t * output_plane = s -> current_frame . f -> data [ plane ] + s -> data_offset [ plane ] ;
+ uint8_t * last_plane = s -> last_frame . f -> data [ plane ] + s -> data_offset [ plane ] ;
+ uint8_t * golden_plane = s -> golden_frame . f -> data [ plane ] + s -> data_offset [ plane ] ;
+ int stride = s -> current_frame . f -> linesize [ plane ] ;
  int plane_width = s -> width >> ( plane && s -> chroma_x_shift ) ;
  int plane_height = s -> height >> ( plane && s -> chroma_y_shift ) ;
  int8_t ( * motion_val ) [ 2 ] = s -> motion_val [ ! ! plane ] ;
  int sb_x , sb_y = slice << ( ! plane && s -> chroma_y_shift ) ;
  int slice_height = sb_y + 1 + ( ! plane && s -> chroma_y_shift ) ;
```

## reveal_clean_9348_10770
- **IDs**: `reveal:train:9348` -> `reveal:train:10770` | **func**: `ff_clean_h263_qscales` | **project**: `debian` | **sim**: 0.9959 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:9348
+++ reveal:train:10770
@@ -1,8 +1,8 @@
 void ff_clean_h263_qscales ( MpegEncContext * s ) {
  int i ;
- int8_t * const qscale_table = s -> current_picture . f . qscale_table ;
+ int8_t * const qscale_table = s -> current_picture . qscale_table ;
  ff_init_qscale_tab ( s ) ;
  for ( i = 1 ;
  i < s -> mb_num ;
  i ++ ) {
  if ( qscale_table [ s -> mb_index2xy [ i ] ] - qscale_table [ s -> mb_index2xy [ i - 1 ] ] > 2 ) qscale_table [ s -> mb_index2xy [ i ] ] = qscale_table [ s -> mb_index2xy [ i - 1 ] ] + 2 ;
```

## reveal_clean_9383_2177
- **IDs**: `reveal:train:9383` -> `reveal:train:2177` | **func**: `xan_wc3_decode_frame` | **project**: `debian` | **sim**: 0.9924 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int xan_wc3_decode_frame ( XanContext * s )`
- **after_sig**: `static int xan_wc3_decode_frame ( XanContext * s , AVFrame * frame )`
```diff
--- reveal:train:9383
+++ reveal:train:2177
@@ -1,6 +1,6 @@
-static int xan_wc3_decode_frame ( XanContext * s ) {
+static int xan_wc3_decode_frame ( XanContext * s , AVFrame * frame ) {
  int width = s -> avctx -> width ;
  int height = s -> avctx -> height ;
  int total_pixels = width * height ;
  unsigned char opcode ;
  unsigned char flag = 0 ;
@@ -57,24 +57,24 @@
  }
  if ( size > total_pixels ) break ;
  if ( opcode < 12 ) {
  flag ^= 1 ;
  if ( flag ) {
- xan_wc3_copy_pixel_run ( s , x , y , size , 0 , 0 ) ;
+ xan_wc3_copy_pixel_run ( s , frame , x , y , size , 0 , 0 ) ;
  }
  else {
  if ( imagedata_size < size ) break ;
- xan_wc3_output_pixel_run ( s , imagedata_buffer , x , y , size ) ;
+ xan_wc3_output_pixel_run ( s , frame , imagedata_buffer , x , y , size ) ;
  imagedata_buffer += size ;
  imagedata_size -= size ;
  }
  }
  else {
  motion_x = sign_extend ( * vector_segment >> 4 , 4 ) ;
  motion_y = sign_extend ( * vector_segment & 0xF , 4 ) ;
  vector_segment ++ ;
- xan_wc3_copy_pixel_run ( s , x , y , size , motion_x , motion_y ) ;
+ xan_wc3_copy_pixel_run ( s , frame , x , y , size , motion_x , motion_y ) ;
  flag = 0 ;
  }
  total_pixels -= size ;
  y += ( x + size ) / width ;
  x = ( x + size ) % width ;
```

## reveal_clean_9424_6082
- **IDs**: `reveal:train:9424` -> `reveal:train:6082` | **func**: `_UTF16BEOpen` | **project**: `chrome` | **sim**: 0.9362 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (statement_added)
- **before_sig**: `static void _UTF16BEOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _UTF16BEOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:9424
+++ reveal:train:6082
@@ -1,6 +1,7 @@
-static void _UTF16BEOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _UTF16BEOpen ( UConverter * cnv , UConverterLoadArgs * pArgs , UErrorCode * pErrorCode ) {
+ ( void ) pArgs ;
  if ( UCNV_GET_VERSION ( cnv ) <= 1 ) {
  _UTF16BEReset ( cnv , UCNV_RESET_BOTH ) ;
  }
  else {
  * pErrorCode = U_ILLEGAL_ARGUMENT_ERROR ;
```

## reveal_clean_9490_16476
- **IDs**: `reveal:train:9490` -> `reveal:train:16476` | **func**: `dissect_ipmi_trace` | **project**: `debian` | **sim**: 0.9984 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:9490
+++ reveal:train:16476
@@ -8,11 +8,11 @@
  tmp = tvb_get_guint8 ( tvb , 0 ) ;
  block_type = ( tmp >> 4 ) & 3 ;
  chn_num = tmp & 0xF ;
  data_type = tvb_get_guint8 ( tvb , 7 ) ;
  col_add_fstr ( pinfo -> cinfo , COL_DEF_SRC , "Channel %d" , chn_num ) ;
- col_set_str ( pinfo -> cinfo , COL_PROTOCOL , val_to_str ( data_type , str_protocol_types , "Reserved (0x%02x)" ) ) ;
+ col_add_str ( pinfo -> cinfo , COL_PROTOCOL , val_to_str ( data_type , str_protocol_types , "Reserved (0x%02x)" ) ) ;
  col_clear ( pinfo -> cinfo , COL_INFO ) ;
  if ( block_type == HPM2_TRACE_PACKET_DATA ) {
  col_set_str ( pinfo -> cinfo , COL_INFO , "Trace Packet Data" ) ;
  }
  else if ( block_type == HPM2_CHN_STATE_NOTIFY ) {
```

## reveal_clean_9498_9306
- **IDs**: `reveal:train:9498` -> `reveal:train:9306` | **func**: `xan_wc3_output_pixel_run` | **project**: `debian` | **sim**: 0.9623 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static inline void xan_wc3_output_pixel_run ( XanContext * s , const unsigned char * pixel_buffer , int x , int y , int pixel_count )`
- **after_sig**: `static inline void xan_wc3_output_pixel_run ( XanContext * s , AVFrame * frame , const unsigned char * pixel_buffer , int x , int y , int pixel_count )`
```diff
--- reveal:train:9498
+++ reveal:train:9306
@@ -1,14 +1,14 @@
-static inline void xan_wc3_output_pixel_run ( XanContext * s , const unsigned char * pixel_buffer , int x , int y , int pixel_count ) {
+static inline void xan_wc3_output_pixel_run ( XanContext * s , AVFrame * frame , const unsigned char * pixel_buffer , int x , int y , int pixel_count ) {
  int stride ;
  int line_inc ;
  int index ;
  int current_x ;
  int width = s -> avctx -> width ;
  unsigned char * palette_plane ;
- palette_plane = s -> current_frame . data [ 0 ] ;
- stride = s -> current_frame . linesize [ 0 ] ;
+ palette_plane = frame -> data [ 0 ] ;
+ stride = frame -> linesize [ 0 ] ;
  line_inc = stride - width ;
  index = y * stride + x ;
  current_x = x ;
  while ( pixel_count && index < s -> frame_size ) {
  int count = FFMIN ( pixel_count , width - current_x ) ;
```

## reveal_clean_9500_16349
- **IDs**: `reveal:train:9500` -> `reveal:train:16349` | **func**: `nsv_parse_NSVf_header` | **project**: `debian` | **sim**: 0.9911 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (error_check)
```diff
--- reveal:train:9500
+++ reveal:train:16349
@@ -58,11 +58,14 @@
  if ( ( unsigned ) table_entries_used >= UINT_MAX / sizeof ( uint32_t ) ) return - 1 ;
  nsv -> nsvs_file_offset = av_malloc_array ( ( unsigned ) table_entries_used , sizeof ( uint32_t ) ) ;
  if ( ! nsv -> nsvs_file_offset ) return AVERROR ( ENOMEM ) ;
  for ( i = 0 ;
  i < table_entries_used ;
- i ++ ) nsv -> nsvs_file_offset [ i ] = avio_rl32 ( pb ) + size ;
+ i ++ ) {
+ if ( avio_feof ( pb ) ) return AVERROR_INVALIDDATA ;
+ nsv -> nsvs_file_offset [ i ] = avio_rl32 ( pb ) + size ;
+ }
  if ( table_entries > table_entries_used && avio_rl32 ( pb ) == MKTAG ( 'T' , 'O' , 'C' , '2' ) ) {
  nsv -> nsvs_timestamps = av_malloc_array ( ( unsigned ) table_entries_used , sizeof ( uint32_t ) ) ;
  if ( ! nsv -> nsvs_timestamps ) return AVERROR ( ENOMEM ) ;
  for ( i = 0 ;
  i < table_entries_used ;
```

## reveal_clean_9515_1585
- **IDs**: `reveal:train:9515` -> `reveal:train:1585` | **func**: `ipvideo_decode_block_opcode_0xD_16` | **project**: `debian` | **sim**: 0.9835 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0xD_16 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0xD_16 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:9515
+++ reveal:train:1585
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0xD_16 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0xD_16 ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  uint16_t P [ 2 ] ;
  uint16_t * pixel_ptr = ( uint16_t * ) s -> pixel_ptr ;
  for ( y = 0 ;
  y < 8 ;
```

## reveal_clean_9520_6620
- **IDs**: `reveal:train:9520` -> `reveal:train:6620` | **func**: `get_pid_environ_val` | **project**: `debian` | **sim**: 0.9237 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:9520
+++ reveal:train:6620
@@ -1,16 +1,21 @@
 static char * get_pid_environ_val ( pid_t pid , char * val ) {
- char temp [ 500 ] ;
+ int temp_size = 500 ;
+ char * temp = malloc ( temp_size ) ;
  int i = 0 ;
  int foundit = 0 ;
  FILE * fp ;
  sprintf ( temp , "/proc/%d/environ" , pid ) ;
  fp = fopen ( temp , "r" ) ;
  if ( fp == NULL ) return NULL ;
  for ( ;
  ;
  ) {
+ if ( i >= temp_size ) {
+ temp_size *= 2 ;
+ temp = realloc ( temp , temp_size ) ;
+ }
  temp [ i ] = fgetc ( fp ) ;
  if ( foundit == 1 && ( temp [ i ] == 0 || temp [ i ] == '\0' || temp [ i ] == EOF ) ) {
  char * ret ;
  temp [ i ] = 0 ;
  ret = malloc ( strlen ( temp ) + 10 ) ;
```

## reveal_clean_9560_6603
- **IDs**: `reveal:train:9560` -> `reveal:train:6603` | **func**: `parse_CTableColumn` | **project**: `debian` | **sim**: 0.9738 | **n_edits**: 6 | **sig_changed**: True | **old_acc**: True (boundary_condition)
- **before_sig**: `static int parse_CTableColumn ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CTableColumn * col , const char * fmt , ... )`
- **after_sig**: `static int parse_CTableColumn ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CTableColumn * col , const char * fmt `
```diff
--- reveal:train:9560
+++ reveal:train:6603
@@ -1,6 +1,6 @@
-static int parse_CTableColumn ( tvbuff_t * tvb , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CTableColumn * col , const char * fmt , ... ) {
+static int parse_CTableColumn ( tvbuff_t * tvb , packet_info * pinfo , int offset , proto_tree * parent_tree , proto_tree * pad_tree , struct CTableColumn * col , const char * fmt , ... ) {
  static const value_string DBAGGTTYPE [ ] = {
  {
  0x0 , "DBAGGTTYPE_BYNONE" }
  , {
  0x1 , "DBAGGTTYPE_SUM" }
@@ -26,11 +26,11 @@
  0xB , "DBAGGTTYPE_EDITDISTANCE" }
  , {
  0 , NULL }
  }
  ;
- proto_item * item ;
+ proto_item * item , * ti_type ;
  proto_tree * tree ;
  va_list ap ;
  struct vtype_data * type ;
  enum vType vtype_val = VT_EMPTY ;
  enum vType vtype_valhi = VT_EMPTY ;
@@ -57,12 +57,15 @@
  else {
  modifier = "|(Unknown, possibly error)" ;
  }
  }
  type = vType_get_type ( vtype_val ) ;
- DISSECTOR_ASSERT ( type != NULL ) ;
- proto_tree_add_string_format_value ( tree , hf_mswsp_ctablecolumn_vtype , tvb , offset , 4 , type -> str , "%s%s" , type -> str , modifier ) ;
+ if ( type == NULL ) {
+ ti_type = proto_tree_add_string ( tree , hf_mswsp_ctablecolumn_vtype , tvb , offset , 4 , "Unknown CTableColumn type" ) ;
+ expert_add_info ( pinfo , ti_type , & ei_mswsp_invalid_variant_type ) ;
+ }
+ else proto_tree_add_string_format_value ( tree , hf_mswsp_ctablecolumn_vtype , tvb , offset , 4 , type -> str , "%s%s" , type -> str , modifier ) ;
  offset += 4 ;
  used = tvb_get_guint8 ( tvb , offset ) ;
  col -> aggregateused = used ;
  proto_tree_add_uint ( tree , hf_mswsp_ctablecolumn_aggused , tvb , offset , 1 , used ) ;
  offset += 1 ;
```

## reveal_clean_9588_15666
- **IDs**: `reveal:train:9588` -> `reveal:train:15666` | **func**: `sexp_to_key` | **project**: `debian` | **sim**: 0.9978 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:9588
+++ reveal:train:15666
@@ -41,11 +41,11 @@
  else elems = pubkey -> elements_pkey ;
  array = gcry_calloc ( strlen ( elems ) + 1 , sizeof ( * array ) ) ;
  if ( ! array ) err = gpg_err_code_from_syserror ( ) ;
  if ( ! err ) {
  if ( is_ecc ) err = sexp_elements_extract_ecc ( list , elems , array , extraspec , want_private ) ;
- else err = sexp_elements_extract ( list , elems , array , pubkey -> name ) ;
+ else err = sexp_elements_extract ( list , elems , array , pubkey -> name , 0 ) ;
  }
  gcry_sexp_release ( list ) ;
  if ( err ) {
  gcry_free ( array ) ;
  ath_mutex_lock ( & pubkeys_registered_lock ) ;
```

## reveal_clean_9636_1940
- **IDs**: `reveal:train:9636` -> `reveal:train:1940` | **func**: `dissect_spoolss_keybuffer` | **project**: `debian` | **sim**: 0.9762 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:9636
+++ reveal:train:1940
@@ -5,8 +5,10 @@
  offset = dissect_ndr_uint32 ( tvb , offset , pinfo , tree , di , drep , hf_keybuffer_size , & size ) ;
  end_offset = offset + ( size * 2 ) ;
  if ( end_offset < offset ) {
  end_offset = tvb_reported_length_remaining ( tvb , offset ) + 1 ;
  }
- while ( offset < end_offset ) offset = dissect_spoolss_uint16uni ( tvb , offset , pinfo , tree , drep , NULL , hf_keybuffer ) ;
+ while ( offset > 0 && offset < end_offset ) {
+ offset = dissect_spoolss_uint16uni ( tvb , offset , pinfo , tree , drep , NULL , hf_keybuffer ) ;
+ }
  return offset ;
  }
```

## reveal_clean_9666_7354
- **IDs**: `reveal:train:9666` -> `reveal:train:7354` | **func**: `main` | **project**: `chrome` | **sim**: 0.9924 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:9666
+++ reveal:train:7354
@@ -12,10 +12,11 @@
  test_priorities ( 1 ) ;
  test_priorities ( 2 ) ;
  test_priorities ( 3 ) ;
  test_evbuffer ( ) ;
  test_evbuffer_find ( ) ;
+ test_evbuffer_readln ( ) ;
  test_bufferevent ( ) ;
  test_bufferevent_watermarks ( ) ;
  test_free_active_base ( ) ;
  test_event_base_new ( ) ;
  http_suite ( ) ;
```

## reveal_clean_9683_14691
- **IDs**: `reveal:train:9683` -> `reveal:train:14691` | **func**: `img_alloc_helper` | **project**: `debian` | **sim**: 0.9519 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:9683
+++ reveal:train:14691
@@ -53,11 +53,13 @@
  else {
  memset ( img , 0 , sizeof ( vpx_image_t ) ) ;
  }
  img -> img_data = img_data ;
  if ( ! img_data ) {
- img -> img_data = img_buf_memalign ( buf_align , ( ( fmt & VPX_IMG_FMT_PLANAR ) ? h * s * bps / 8 : h * s ) ) ;
+ const uint64_t alloc_size = ( fmt & VPX_IMG_FMT_PLANAR ) ? ( uint64_t ) h * s * bps / 8 : ( uint64_t ) h * s ;
+ if ( alloc_size != ( size_t ) alloc_size ) goto fail ;
+ img -> img_data = img_buf_memalign ( buf_align , ( size_t ) alloc_size ) ;
  img -> img_data_owner = 1 ;
  }
  if ( ! img -> img_data ) goto fail ;
  img -> fmt = fmt ;
  img -> bit_depth = ( fmt & VPX_IMG_FMT_HIGH ) ? 16 : 8 ;
```

## reveal_clean_9729_11237
- **IDs**: `reveal:train:9729` -> `reveal:train:11237` | **func**: `av_image_fill_pointers` | **project**: `debian` | **sim**: 0.9893 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:9729
+++ reveal:train:11237
@@ -16,11 +16,11 @@
  for ( i = 0 ;
  i < 4 ;
  i ++ ) has_plane [ desc -> comp [ i ] . plane ] = 1 ;
  total_size = size [ 0 ] ;
  for ( i = 1 ;
- has_plane [ i ] && i < 4 ;
+ i < 4 && has_plane [ i ] ;
  i ++ ) {
  int h , s = ( i == 1 || i == 2 ) ? desc -> log2_chroma_h : 0 ;
  data [ i ] = data [ i - 1 ] + size [ i - 1 ] ;
  h = ( height + ( 1 << s ) - 1 ) >> s ;
  if ( linesizes [ i ] > INT_MAX / h ) return AVERROR ( EINVAL ) ;
```

## reveal_clean_9755_3153
- **IDs**: `reveal:train:9755` -> `reveal:train:3153` | **func**: `BN_MASK` | **project**: `debian` | **sim**: 0.9885 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:9755
+++ reveal:train:3153
@@ -137,10 +137,11 @@
  int BN_asc2bn ( BIGNUM * * a , const char * str ) ;
  int BN_gcd ( BIGNUM * r , const BIGNUM * a , const BIGNUM * b , BN_CTX * ctx ) ;
  int BN_kronecker ( const BIGNUM * a , const BIGNUM * b , BN_CTX * ctx ) ;
  BIGNUM * BN_mod_inverse ( BIGNUM * ret , const BIGNUM * a , const BIGNUM * n , BN_CTX * ctx ) ;
  BIGNUM * BN_mod_sqrt ( BIGNUM * ret , const BIGNUM * a , const BIGNUM * n , BN_CTX * ctx ) ;
+ void BN_consttime_swap ( BN_ULONG swap , BIGNUM * a , BIGNUM * b , int nwords ) ;
  # ifndef OPENSSL_NO_DEPRECATED BIGNUM * BN_generate_prime ( BIGNUM * ret , int bits , int safe , const BIGNUM * add , const BIGNUM * rem , void ( * callback ) ( int , int , void * ) , void * cb_arg ) ;
  int BN_is_prime ( const BIGNUM * p , int nchecks , void ( * callback ) ( int , int , void * ) , BN_CTX * ctx , void * cb_arg ) ;
  int BN_is_prime_fasttest ( const BIGNUM * p , int nchecks , void ( * callback ) ( int , int , void * ) , BN_CTX * ctx , void * cb_arg , int do_trial_division ) ;
  # endif int BN_generate_prime_ex ( BIGNUM * ret , int bits , int safe , const BIGNUM * add , const BIGNUM * rem , BN_GENCB * cb ) ;
  int BN_is_prime_ex ( const BIGNUM * p , int nchecks , BN_CTX * ctx , BN_GENCB * cb ) ;
@@ -227,11 +228,15 @@
  \ if ( _bnum2 != NULL ) {
  \ assert ( ( _bnum2 -> top == 0 ) || \ ( _bnum2 -> d [ _bnum2 -> top - 1 ] != 0 ) ) ;
  \ bn_pollute ( _bnum2 ) ;
  \ }
  \ }
- while ( 0 ) # define bn_fix_top ( a ) bn_check_top ( a ) # else # define bn_pollute ( a ) # define bn_check_top ( a ) # define bn_fix_top ( a ) bn_correct_top ( a ) # endif # define bn_correct_top ( a ) \ {
+ while ( 0 ) # define bn_fix_top ( a ) bn_check_top ( a ) # define bn_check_size ( bn , bits ) bn_wcheck_size ( bn , ( ( bits + BN_BITS2 - 1 ) ) / BN_BITS2 ) # define bn_wcheck_size ( bn , words ) \ do {
+ \ const BIGNUM * _bnum2 = ( bn ) ;
+ \ assert ( words <= ( _bnum2 ) -> dmax && words >= ( _bnum2 ) -> top ) ;
+ \ }
+ while ( 0 ) # else # define bn_pollute ( a ) # define bn_check_top ( a ) # define bn_fix_top ( a ) bn_correct_top ( a ) # define bn_check_size ( bn , bits ) # define bn_wcheck_size ( bn , words ) # endif # define bn_correct_top ( a ) \ {
  \ BN_ULONG * ftl ;
  \ int tmp_top = ( a ) -> top ;
  \ if ( tmp_top > 0 ) \ {
  \ for ( ftl = & ( ( a ) -> d [ tmp_top - 1 ] ) ;
  tmp_top > 0 ;
```

## reveal_clean_9758_10947
- **IDs**: `reveal:train:9758` -> `reveal:train:10947` | **func**: `evsignal_cb` | **project**: `chrome` | **sim**: 0.8889 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:9758
+++ reveal:train:10947
@@ -1,7 +1,10 @@
 static void evsignal_cb ( int fd , short what , void * arg ) {
  static char signals [ 1 ] ;
  # ifdef WIN32 SSIZE_T n ;
  # else ssize_t n ;
  # endif n = recv ( fd , signals , sizeof ( signals ) , 0 ) ;
- if ( n == - 1 ) event_err ( 1 , "%s: read" , __func__ ) ;
+ if ( n == - 1 ) {
+ int err = EVUTIL_SOCKET_ERROR ( ) ;
+ if ( ! error_is_eagain ( err ) ) event_err ( 1 , "%s: read" , __func__ ) ;
  }
+ }
```

## reveal_clean_9769_16479
- **IDs**: `reveal:train:9769` -> `reveal:train:16479` | **func**: `_IMAPFromUnicodeWithOffsets` | **project**: `chrome` | **sim**: 0.9997 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _IMAPFromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _IMAPFromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:9769
+++ reveal:train:16479
@@ -1,6 +1,6 @@
-static void _IMAPFromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _IMAPFromUnicodeWithOffsets ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  const UChar * source , * sourceLimit ;
  uint8_t * target , * targetLimit ;
  int32_t * offsets ;
  int32_t length , targetCapacity , sourceIndex ;
```

## reveal_clean_9788_14509
- **IDs**: `reveal:train:9788` -> `reveal:train:14509` | **func**: `vp9_get_frame_buffer` | **project**: `chrome` | **sim**: 0.9623 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (zero_init)
```diff
--- reveal:train:9788
+++ reveal:train:14509
@@ -9,10 +9,11 @@
  }
  if ( i == int_fb_list -> num_internal_frame_buffers ) return - 1 ;
  if ( int_fb_list -> int_fb [ i ] . size < min_size ) {
  int_fb_list -> int_fb [ i ] . data = ( uint8_t * ) vpx_realloc ( int_fb_list -> int_fb [ i ] . data , min_size ) ;
  if ( ! int_fb_list -> int_fb [ i ] . data ) return - 1 ;
+ vpx_memset ( int_fb_list -> int_fb [ i ] . data , 0 , min_size ) ;
  int_fb_list -> int_fb [ i ] . size = min_size ;
  }
  fb -> data = int_fb_list -> int_fb [ i ] . data ;
  fb -> size = int_fb_list -> int_fb [ i ] . size ;
  int_fb_list -> int_fb [ i ] . in_use = 1 ;
```

## reveal_clean_9791_15960
- **IDs**: `reveal:train:9791` -> `reveal:train:15960` | **func**: `T_UConverter_getNextUChar_UTF32_LE` | **project**: `chrome` | **sim**: 0.998 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UChar32 T_UConverter_getNextUChar_UTF32_LE ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static UChar32 U_CALLCONV T_UConverter_getNextUChar_UTF32_LE ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:9791
+++ reveal:train:15960
@@ -1,6 +1,6 @@
-static UChar32 T_UConverter_getNextUChar_UTF32_LE ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static UChar32 U_CALLCONV T_UConverter_getNextUChar_UTF32_LE ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  const uint8_t * mySource ;
  UChar32 myUChar ;
  int32_t length ;
  mySource = ( const uint8_t * ) args -> source ;
  if ( mySource >= ( const uint8_t * ) args -> sourceLimit ) {
```

## reveal_clean_9797_10502
- **IDs**: `reveal:train:9797` -> `reveal:train:10502` | **func**: `jas_image_readcmpt` | **project**: `debian` | **sim**: 0.9703 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:9797
+++ reveal:train:10502
@@ -11,10 +11,13 @@
  if ( cmptno < 0 || cmptno >= image -> numcmpts_ ) {
  return - 1 ;
  }
  cmpt = image -> cmpts_ [ cmptno ] ;
  if ( x >= cmpt -> width_ || y >= cmpt -> height_ || x + width > cmpt -> width_ || y + height > cmpt -> height_ ) {
+ return - 1 ;
+ }
+ if ( ! jas_matrix_numrows ( data ) || ! jas_matrix_numcols ( data ) ) {
  return - 1 ;
  }
  if ( jas_matrix_numrows ( data ) != height || jas_matrix_numcols ( data ) != width ) {
  if ( jas_matrix_resize ( data , height , width ) ) {
  return - 1 ;
```
